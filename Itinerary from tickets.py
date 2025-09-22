# Itinerary from tickets
# https://www.geeksforgeeks.org/dsa/find-itinerary-from-a-given-list-of-tickets/



def findItinerary(tickets):
    src_to_dst = {}
    destinations = set()
    
    for src, dst in tickets:
        src_to_dst[src] = dst
        destinations.add(dst)

    start = None
    for src in src_to_dst:
        if src not in destinations:
            start = src
            break

    itinerary = []
    while start in src_to_dst:
        next_city = src_to_dst[start]
        itinerary.append(f"{start} -> {next_city}")
        start = next_city
    
    return itinerary


tickets1 = [
    ("Chennai", "Bangalore"),
    ("Bombay", "Delhi"),
    ("Goa", "Chennai"),
    ("Delhi", "Goa")
]

print(findItinerary(tickets1))
tickets2 = [
    ("New York", "Chicago"),
    ("Denver", "San Francisco"),
    ("Chicago", "Denver"),
    ("San Francisco", "Los Angeles")
]

print(findItinerary(tickets2))