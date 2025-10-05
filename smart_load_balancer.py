import random

def optimize_schedule(appliances, grid_price, solar_hours):
    schedule = {}
    for app, (power, duration) in appliances.items():
        # Assign off-peak slots first (lower grid price or solar hours)
        preferred_hours = []
        for hour in range(24):
            if hour in solar_hours:
                preferred_hours.append(hour)
        while len(preferred_hours) < duration:
            # Fill remaining with off-peak hours (0-6 AM, 22-23 PM)
            off_peak = [h for h in range(24) if h not in solar_hours]
            preferred_hours += off_peak
        schedule[app] = preferred_hours[:duration]
    return schedule

def calculate_energy_cost(schedule, appliances, grid_price, solar_hours):
    total_cost = 0
    total_emissions = 0
    for app, hours in schedule.items():
        power, _ = appliances[app]
        for h in hours:
            if h in solar_hours:
                cost = 0
                emissions = 0
            else:
                cost = power / 1000 * grid_price
                emissions = power / 1000 * 0.82  # kg CO2 per kWh
            total_cost += cost
            total_emissions += emissions
    return total_cost, total_emissions

def display_schedule(schedule):
    print("\n🕒 Optimized Appliance Schedule:")
    for app, hours in schedule.items():
        print(f"{app}: Hours {', '.join(map(str, hours))}")

def main():
    print("⚡ Smart Load Balancer: Optimize Energy Usage ⚡")
    appliances = {}
    n = int(input("Enter number of appliances: "))
    for _ in range(n):
        name = input("Appliance Name: ")
        power = float(input("Power Rating (Watts): "))
        duration = int(input("Daily Usage Hours: "))
        appliances[name] = (power, duration)

    grid_price = float(input("Enter grid electricity price (₹/kWh): "))
    solar_hours = list(map(int, input("Enter solar available hours (comma-separated 0-23): ").split(',')))

    schedule = optimize_schedule(appliances, grid_price, solar_hours)
    display_schedule(schedule)

    cost, emissions = calculate_energy_cost(schedule, appliances, grid_price, solar_hours)
    print(f"\nEstimated Daily Cost: ₹{cost:.2f}")
    print(f"Estimated Daily CO₂ Emissions: {emissions:.2f} kg")
    print("\n💡 Recommendation: Run high-power appliances during solar hours or off-peak grid hours to save money and reduce emissions!")

if __name__ == "__main__":
    main()
