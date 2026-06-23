capitals = {"UK": "London","Netherlands": "Amsterdam"}
print(capitals)
capitals["India"]="New Dehli"
print(capitals)
print(capitals["UK"])
del(capitals["Netherlands"])
if "Netherlands"in capitals:
    print("Yes, it is present")
else:
    print("No, cannot be found")