from a3_fixed import Novel, longest, pages_of

best = longest(Novel(100), Novel(200))
reveal_type(best)
best.chapters()
pages_of("not a book")  # must be flagged
