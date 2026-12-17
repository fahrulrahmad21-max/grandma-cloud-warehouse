LINE = "Grandma, I'm a cloud engineer: I keep other people's photos in a sky warehouse and apologize when the warehouse forgets where it put them."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
