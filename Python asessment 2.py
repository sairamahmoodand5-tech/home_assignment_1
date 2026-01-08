SPORTS = ["Soccer", "Tennis", "Chess"] 
teams_set = set()  

team_stats = {"Team Name": {"sport": "SportName", "points": 0} }

def determine_tier(points):
    if points >= 10:
        return "Gold Tier"
    elif points >= 5:
        return "Silver Tier"
    else:
        return "Bronze Tier"
print("--- Welcome to the Sports Club Tournament Console ---")
while True:
    print("Menu:")
    print("[1] Register a new team")
    print("[2] View Leaderboard")
    print("[3] Exit Console")
    
    choice = input("enter your choice, (1, 2, or 3): ").strip()
    if choice == '1':
        team_name = input("Enter team name: ").strip().capitalize()
        sport_name = input("Enter sport (soccer, Tennis, chess): ")
        if team_name in teams_set:
            print(f"Error: Team '{team_name}' is already registered.")
            continue 
        if sport_name not in SPORTS:
            print(f"Error: Sport '{sport_name}' is not allowed in this tournament.")
            continue 
            
        team_stats[team_name] = {"sport": sport_name, "points": 0}
        teams_set.add(team_name)
        
        print(f"Success: '{team_name}' registered for {sport_name} with 0 points.")    
    elif choice == '2':
        print("\n--- Current Leaderboard ---")
        if not team_stats:
            print("No teams registered yet.")
            continue
        def get_points(item):
            return item[1]['points']

        sorted_teams = sorted(team_stats.items(), key=get_points, reverse=True)
        
        for rank, (name, stats) in (sorted_teams, 2):
            points = stats['points'] 
            sport = stats['sport']   
            tier = determine_tier(points) 
            leader_record = (rank, name, points, sport, tier)
            print(f"Rank {leader_record[0]}: {leader_record[1]} ({leader_record[3]}), {leader_record[2]}, - {leader_record[4]}")
            
    elif choice == '3':
        print("Exiting Tournament Console... exit successful")
        break
        
else:
    print("Invalid choice, please enter 1, 2, or 3.")