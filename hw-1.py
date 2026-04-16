def stars_count(star, stars_num):
    if stars_num == 1:
        return star

    return star + stars_count(star, stars_num - 1)

print(stars_count(star = "*", stars_num = 5))
