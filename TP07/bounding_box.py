def bounding_box(pts):
    return  (min(x for x, y in pts),
            min(y for x, y in pts),
            max(x for x, y in pts),
            max(y for x, y in pts))