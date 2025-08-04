txt = "malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn"
group1 = f"{txt[:24]}"
group2 = f"{txt[25:55]}"
group3 = f"{txt[55:90]}"
group4 = f"{txt[90:111]}"

print(len(group1))
print(len(group2))
print(len(group3))
print(len(group4))


print(group1)
print(group2)
print(group3)
print(group4)