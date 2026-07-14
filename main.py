from planner.trip_planner import plan_trip

# Step 1: Ask for travel preferences
preferences = input("Enter your travel preferences: ")

# Step 2: Ask the user to choose a destination
destination = input("Enter the destination you want to know more about: ")

# Step 3: Run the complete travel planner
plan_trip(preferences, destination)