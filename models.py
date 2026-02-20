
class Station:
    def __init__(self, name, km):
        self.name = name
        self.km = km
    def __str__(self):
        return self.name

class Route:
    base = 2.0
    price_per_km = 0.25
    speed = 90
    def __init__(self,start:Station,end:Station,ticket_type, korting,aantal, stations_list:list):
        self.start = start
        self.end = end
        self.ticket_type = ticket_type
        self.korting = korting
        self.stations_list = stations_list
        self.aantal = int(aantal)

        self.distance = abs(start.km - end.km)
        self.time = self.distance / self.speed * 60
        if self.time // 60 == 1:
            self.time_text = f'Time: {self.time // 60:.0f} hour {self.time % 60:.0f} minutes.'
        elif self.time // 60 == 0:
            self.time_text = f'Time: {self.time:.0f} minutes.'
        else:
            self.time_text = f'Time {self.time // 60 :.0f} hours {self.time % 60:.0f} minutes.'
    def calculate_price(self):
        if self.ticket_type == 'Dagretour':
            if self.korting == 'Nee':
                return (self.base * 2 + self.distance * self.price_per_km * 2) * self.aantal
            else:
                return ((self.base * 2 + self.distance * self.price_per_km * 2) * 0.60)* self.aantal
        else:
            if self.korting == 'Nee':
                return (self.base + self.distance * self.price_per_km)* self.aantal
            else:
                return ((self.base + self.distance * self.price_per_km) *0.60)* self.aantal
    def journey_stations(self):
        start_idx = self.stations_list.index(self.start)
        end_idx = self.stations_list.index(self.end)
        if start_idx < end_idx:
            return self.stations_list[start_idx:end_idx + 1]
        else:
            return self.stations_list[end_idx:start_idx + 1][::-1]
    """ 
    def __str__(self):
        hours = int(self.time // 60)
        minutes = int(self.time % 60)
        time_str = f"{hours}h {minutes}min" if hours > 0 else f"{minutes}min"

        stations_str = " → ".join([s.name for s in self.journey_stations()])
        return(
            f"Route: {stations_str}\n"
            f"Distance: {self.distance} km\n"
            f"Time: "
            f"{time_str}\n"
            f"Price: €{self.calculate_price():.2f}"
        )
        """
"""
base = 2.0
price_per_km = 0.25
speed = 90

stations_names = [s['name'] for s in data['stations']]
stations_list = [s['name'].lower() for s in data['stations']]
start_idx = stations_list.index(start_input)
end_idx = stations_list.index(end_input)

if start_idx<end_idx:
    journey_stations = stations_names[start_idx:end_idx+1]
else:
    journey_stations = stations_names[end_idx:start_idx+1][::-1]

if start_input in stations and end_input in stations:
    distance = abs(
        stations[start_input] - stations[end_input]
    )
    price = base + distance * price_per_km
    time = distance / speed * 60
    print("Route:", " → ".join(journey_stations))
    print("Distance:", distance, "km")
    print(f'Price: €{price:.2f}')
    if time //60 >1:
        hour = 'hours'
        print(f'Time: {time // 60:.0f} {hour} and {time % 60:.0f} minutes')
    elif time // 60 == 1:
        hour = 'hour'
        print(f'Time: {time // 60:.0f} {hour} and {time % 60:.0f} minutes')
    else:
        print(f'Time: {time % 60:.0f} minutes')
#    print(f'Time: {time // 60:.0f} {hour} and {time % 60:.0f} minutes')
else:
    print("Station not found")
"""

