from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session


from . import models
from . import schemas
from .database import SessionLocal, engine
from .ml_service import predict_category
from .priority_service import predict_priority
from .rag_service import retrieve_documents
from .llm_service import generate_solution
from .schemas import TicketCreate, TicketResponse, TicketUpdate,  TicketActivityResponse



models.Base.metadata.create_all(bind=engine)


app = FastAPI(title="AI IT Helpdesk API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "AI IT Helpdesk API is running"}


# Create a ticket
@app.post("/tickets", response_model=TicketResponse)
def create_ticket(
    ticket: TicketCreate,
    db: Session = Depends(get_db)
):
    predicted_category = predict_category(
        ticket.title,
        ticket.description
    )

    predicted_priority = predict_priority(
    ticket.title,
    ticket.description
)

    new_ticket = models.Ticket(
        title=ticket.title,
        description=ticket.description,
        category=predicted_category,
        priority=predicted_priority
    )

    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)

    created_activity = models.TicketActivity(
        ticket_id=new_ticket.id,
        action="Ticket created"
    )

    classification_activity = models.TicketActivity(
        ticket_id=new_ticket.id,
        action=f"AI classified ticket as {predicted_category}"
    )

    priority_activity = models.TicketActivity(
        ticket_id=new_ticket.id,
        action=f"Priority assigned as {predicted_priority}"
    )

    db.add(created_activity)
    db.add(classification_activity)
    db.add(priority_activity)
    db.commit()

    return new_ticket


# Get all tickets
@app.get("/tickets", response_model=list[TicketResponse])
def get_tickets(
    db: Session = Depends(get_db)
):
    return db.query(models.Ticket).all()


# Get one ticket
@app.get("/tickets/{ticket_id}", response_model=TicketResponse)
def get_ticket(
    ticket_id: int,
    db: Session = Depends(get_db)
):
    ticket = db.query(models.Ticket).filter(
        models.Ticket.id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return ticket


# Update ticket status
@app.put("/tickets/{ticket_id}", response_model=TicketResponse)
def update_ticket(
    ticket_id: int,
    ticket_update: TicketUpdate,
    db: Session = Depends(get_db)
):
    ticket = db.query(models.Ticket).filter(
        models.Ticket.id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    old_status = ticket.status

    ticket.status = ticket_update.status

    db.commit()
    db.refresh(ticket)

    if old_status != ticket.status:
     activity = models.TicketActivity(
        ticket_id=ticket.id,
        action=f"Status changed from {old_status} to {ticket.status}"
    )

    db.add(activity)
    db.commit()

    return ticket

@app.get(
    "/tickets/{ticket_id}/activities",
    response_model=list[TicketActivityResponse]
)
def get_ticket_activities(
    ticket_id: int,
    db: Session = Depends(get_db)
):
    activities = (
        db.query(models.TicketActivity)
        .filter(models.TicketActivity.ticket_id == ticket_id)
        .order_by(models.TicketActivity.created_at.asc())
        .all()
    )

    return activities


@app.get("/tickets/{ticket_id}/suggest")
def suggest_solution(
    ticket_id: int,
    db: Session = Depends(get_db)
):
    ticket = (
        db.query(models.Ticket)
        .filter(models.Ticket.id == ticket_id)
        .first()
    )

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    documents = retrieve_documents(
        ticket.title,
        ticket.description
    )

    ai_result = generate_solution(
        title=ticket.title,
        description=ticket.description,
        category=ticket.category,
        priority=ticket.priority,
        documents=documents,
    )

    sources_text = ", ".join(
        ai_result["sources"]
    )

    recommendation_record = models.TicketRecommendation(
        ticket_id=ticket.id,
        recommendation=ai_result["recommendation"],
        sources=sources_text,
        review_status="Pending",
    )

    db.add(recommendation_record)

 
    activity = models.TicketActivity(
        ticket_id=ticket.id,
        action="AI recommendation generated"
    )

    db.add(activity)

    db.commit()
    db.refresh(recommendation_record)

   
    return {
        "recommendation_id": recommendation_record.id,
        "ticket_id": ticket.id,
        "category": ticket.category,
        "priority": ticket.priority,
        "recommendation": recommendation_record.recommendation,
        "sources": ai_result["sources"],
        "review_status": recommendation_record.review_status,
    }

@app.put("/recommendations/{recommendation_id}/review")
def review_recommendation(
    recommendation_id: int,
    review: schemas.RecommendationReview,
    db: Session = Depends(get_db)
):
    recommendation = (
        db.query(models.TicketRecommendation)
        .filter(
            models.TicketRecommendation.id == recommendation_id
        )
        .first()
    )

    if not recommendation:
        raise HTTPException(
            status_code=404,
            detail="Recommendation not found"
        )

    allowed_statuses = [
        "Approved",
        "Edited",
        "Rejected",
    ]

    if review.status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid review status"
        )

    recommendation.review_status = review.status

    if review.status == "Edited":
        if not review.edited_recommendation:
            raise HTTPException(
                status_code=400,
                detail="Edited recommendation is required"
            )

        recommendation.edited_recommendation = (
            review.edited_recommendation
        )

        action_text = "AI recommendation edited by IT staff"

    elif review.status == "Approved":
        action_text = "AI recommendation approved"

    else:
        action_text = "AI recommendation rejected"

    activity = models.TicketActivity(
        ticket_id=recommendation.ticket_id,
        action=action_text
    )

    db.add(activity)
    db.commit()
    db.refresh(recommendation)

    return {
        "id": recommendation.id,
        "ticket_id": recommendation.ticket_id,
        "recommendation": recommendation.recommendation,
        "edited_recommendation": recommendation.edited_recommendation,
        "review_status": recommendation.review_status,
    }