from snacktime import random_snack, random_veg, random_treat, recipe_salad

print("Snack:", random_snack(seed=7))
print("Veg  :", random_veg(seed=7))
print("Treat:", random_treat(seed=7))
print("Salad:\n", recipe_salad(serves=2, dressing="balsamic"))
