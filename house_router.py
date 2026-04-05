@router.patch("/{house_id}")
def update(house_id: int,
           title: str = None,
           city: str = None,
           price_per_night: float = None,
           rooms: int = None,
           session: Session = Depends(get_session)):
    return update_house(session, house_id, title, city, price_per_night, rooms)

@router.get("/all", response_model=list[House])
def get_all(session: Session = Depends(get_session)):
    return get_all_houses(session)
