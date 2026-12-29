def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it
    rating = 0
    for t, m in zip(taste, movie):
        if m > 0:
            rating += t * m
        else:
            rating += m

    return rating

    
