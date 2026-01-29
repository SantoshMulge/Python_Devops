print(data['name'][1]) 
TypeError: list indices must be integers or slices, not str

Reason 
This error tells you exactly what’s wrong:
data is a list, not a dictionary
So you cannot access it using a string key ('name').

How to fix it (correct ways)
1️⃣ First, inspect the JSON structure (critical step)

Always do this once:

print(type(data))
print(data)

================================================================