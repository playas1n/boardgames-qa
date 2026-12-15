def can_book(players, minimum, maximum, copies):
    return copies > 0 and minimum <= players <= maximum
