from fastapi import HTTPException,Depends,APIRouter
from app.schemas.event import EventCreate,EventResponse,EventUpdate
from app.models.event import Event
from app.models.user import User
from app.core.dependencies import get_db,get_current_user,required_role
from sqlalchemy.orm import Session



router=APIRouter(prefix="/events",tags=["Events"])



@router.post("/",response_model=EventResponse,status_code=201)
def create_event(event_data: EventCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(required_role(["organizer"]))):
    
    new_event = Event(
        organizer_id=current_user.id,
        title=event_data.title,
        description=event_data.description,
        venue_name=event_data.venue_name,
        venue_address=event_data.venue_address,
        event_date=event_data.event_date
    )

    # Save event
    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return new_event


@router.get("/",response_model=EventResponse)
def get_all_events(db:Session=Depends(get_db)):
    events=db.query(Event).filter(Event.is_active==True).all()

    return events


@router.get("/{event_id}",response_model=EventResponse)
def get_event_detail(event_id:int,db:Session=Depends(get_db)):
     event = db.query(Event).filter(
        Event.id == event_id,
        Event.is_active == True
     ).first()

     if event is None: 
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

     return event

@router.put("/{event_id}", response_model=EventResponse)
def update_event(
    event_id: int,
    event_data: EventUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(required_role(["organizer"]))
):
    
    event = db.query(Event).filter(
        Event.id == event_id,
        Event.organizer_id == current_user.id
    ).first()

    if event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found or you do not own this event"
        )

    # Get only the fields provided by the user
    update_data = event_data.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    # Update the event fields
    for field, value in update_data.items():
        setattr(event, field, value)

    db.commit()
    db.refresh(event)

    return event





