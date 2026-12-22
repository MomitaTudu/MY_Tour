"""Shared tour package and experience catalogue for browsing and booking."""

DESTINATION_DETAILS = {
    'odisha': {
        'state': 'Odisha',
        'intro': 'Odisha brings together ancient temples, lively coastal towns, crafts and varied natural landscapes. Explore its heritage and shoreline at a relaxed pace.',
        'highlights': ['Puri and the Jagannath Temple', 'Konark Sun Temple and coastal scenery', 'Chilika Lake, local crafts and cuisine'],
    },
    'tamil-nadu': {
        'state': 'Tamil Nadu',
        'intro': 'Tamil Nadu is known for grand temple architecture, historic cities, hill stations and a distinctive food culture. Build a trip around its heritage, scenery and local traditions.',
        'highlights': ['Dravidian temples and historic sites', 'Hill country and scenic escapes', 'Tamil cuisine, arts and local culture'],
    },
    'rajasthan': {
        'state': 'Rajasthan',
        'intro': 'Discover Rajasthan’s grand forts, desert landscapes, colorful markets and distinctive food. From royal cities to quiet desert towns, the state offers a rich mix of history and local culture.',
        'highlights': ['Historic forts and palaces', 'Desert landscapes and heritage towns', 'Rajasthani crafts, music and cuisine'],
    },
    'goa': {
        'state': 'Goa',
        'intro': 'Goa pairs relaxed beaches with Portuguese-era architecture, coastal food and lively local markets. Explore its shoreline, historic towns and green inland villages.',
        'highlights': ['Beaches and coastal sunsets', 'Old Goa churches and forts', 'Goan food, spice trails and village markets'],
    },
    'kerala': {
        'state': 'Kerala',
        'intro': 'Kerala is known for tranquil backwaters, green landscapes, hill country and a rich food and cultural tradition. It is a welcoming choice for a restful, nature-led trip.',
        'highlights': ['Backwater boat rides', 'Tea gardens and green hill country', 'Kerala wildlife, cuisine and culture'],
    },
    'uttar-pradesh': {
        'state': 'Uttar Pradesh',
        'intro': 'Uttar Pradesh brings together landmark architecture, sacred riverside towns, historic cities and a deep cultural heritage. Explore its many stories through local guides, food and traditions.',
        'highlights': ['Taj Mahal and Agra Fort', 'Varanasi’s ghats and old-city lanes', 'Historic sites, crafts and regional food'],
    },
    'ladakh': {
        'state': 'Ladakh',
        'intro': 'Ladakh offers high mountain scenery, peaceful monasteries and distinctive Himalayan culture. Plan for altitude and changing weather when arranging your visit.',
        'highlights': ['Leh town and mountain monasteries', 'High-altitude Himalayan landscapes', 'Local Ladakhi culture and cuisine'],
    },
    'jharkhand': {
        'state': 'Jharkhand',
        'intro': 'Jharkhand offers forested landscapes, waterfalls and a rich range of local cultures. Discover its natural highlights and regional traditions with time to explore.',
        'highlights': ['Waterfalls and forest scenery', 'Wildlife and outdoor experiences', 'Local crafts, food and cultural traditions'],
    },
    'west-bengal': {
        'state': 'West Bengal',
        'intro': 'West Bengal spans Kolkata’s historic streets, Darjeeling’s mountain views and the landscapes of the Sundarbans. The state offers a varied mix of culture, nature and food.',
        'highlights': ['Kolkata heritage and city culture', 'Darjeeling hills and tea gardens', 'Sundarbans landscapes and Bengali cuisine'],
    },
}

DESTINATION_STATES = [
    {'name': 'Odisha', 'slug': 'odisha', 'label': 'Odisha'},
    {'name': 'Tamil Nadu', 'slug': 'tamil-nadu', 'label': 'Tamil Nadu'},
    {'name': 'Rajasthan', 'slug': 'rajasthan', 'label': 'Rajasthan'},
    {'name': 'Goa', 'slug': 'goa', 'label': 'Goa'},
    {'name': 'Kerala', 'slug': 'kerala', 'label': 'Kerala'},
    {'name': 'Uttar Pradesh', 'slug': 'uttar-pradesh', 'label': 'Uttar Pradesh'},
    {'name': 'Ladakh', 'slug': 'ladakh', 'label': 'Ladakh'},
    {'name': 'Jharkhand', 'slug': 'jharkhand', 'label': 'Jharkhand'},
    {'name': 'West Bengal', 'slug': 'west-bengal', 'label': 'West Bengal'},
]

TOUR_PACKAGES = [
    {'name': 'Odisha Temple & Coast Tour', 'destination': 'Odisha', 'days': 4, 'price': 14500, 'experience': 'heritage'},
    {'name': 'Puri, Konark & Chilika Escape', 'destination': 'Odisha', 'days': 5, 'price': 18500, 'experience': 'beach'},
    {'name': 'Tamil Nadu Temple Trail', 'destination': 'Tamil Nadu', 'days': 5, 'price': 20500, 'experience': 'heritage'},
    {'name': 'Tamil Nadu Hills & Heritage', 'destination': 'Tamil Nadu', 'days': 4, 'price': 17500, 'experience': 'adventure'},
    {'name': 'Jaipur Heritage Tour', 'destination': 'Rajasthan', 'days': 3, 'price': 12500, 'experience': 'heritage'},
    {'name': 'Jaipur Forts & Bazaars', 'destination': 'Rajasthan', 'days': 2, 'price': 9500, 'experience': 'heritage'},
    {'name': 'Desert & Royal Rajasthan', 'destination': 'Rajasthan', 'days': 4, 'price': 18500, 'experience': 'desert'},
    {'name': 'Goa Beach & Fort Escape', 'destination': 'Goa', 'days': 3, 'price': 12000, 'experience': 'beach'},
    {'name': 'South Goa Coastal Retreat', 'destination': 'Goa', 'days': 4, 'price': 15500, 'experience': 'beach'},
    {'name': 'Goa Heritage & Spice Trail', 'destination': 'Goa', 'days': 3, 'price': 13500, 'experience': 'heritage'},
    {'name': 'Kerala Backwater Retreat', 'destination': 'Kerala', 'days': 3, 'price': 15000, 'experience': 'backwaters'},
    {'name': 'Munnar Hills & Tea Gardens', 'destination': 'Kerala', 'days': 4, 'price': 19500, 'experience': 'wildlife'},
    {'name': 'Kerala Wildlife & Nature Tour', 'destination': 'Kerala', 'days': 4, 'price': 22000, 'experience': 'wildlife'},
    {'name': 'Agra Taj Mahal Escape', 'destination': 'Uttar Pradesh', 'days': 3, 'price': 12500, 'experience': 'heritage'},
    {'name': 'Varanasi Cultural Tour', 'destination': 'Uttar Pradesh', 'days': 3, 'price': 11000, 'experience': 'heritage'},
    {'name': 'Ganges & Heritage Trail', 'destination': 'Uttar Pradesh', 'days': 4, 'price': 15500, 'experience': 'heritage'},
    {'name': 'Ladakh Himalayan Adventure', 'destination': 'Ladakh', 'days': 5, 'price': 29000, 'experience': 'adventure'},
    {'name': 'Nubra Valley & Pangong Journey', 'destination': 'Ladakh', 'days': 6, 'price': 35500, 'experience': 'adventure'},
    {'name': 'Ladakh Monastery & Mountain Tour', 'destination': 'Ladakh', 'days': 4, 'price': 24500, 'experience': 'heritage'},
    {'name': 'Jharkhand Forest & Waterfall Tour', 'destination': 'Jharkhand', 'days': 4, 'price': 14500, 'experience': 'wildlife'},
    {'name': 'Kolkata & Sundarbans Journey', 'destination': 'West Bengal', 'days': 5, 'price': 24500, 'experience': 'wildlife'},
    {'name': 'Darjeeling Hills Escape', 'destination': 'West Bengal', 'days': 4, 'price': 20000, 'experience': 'adventure'},
]

EXPERIENCES = [
    {'slug': 'wildlife', 'title': 'Nature & Wildlife Escapes', 'description': 'Green hills, quiet trails and time outdoors.', 'icon': 'fa-leaf'},
    {'slug': 'heritage', 'title': 'Heritage & Cultural Tours', 'description': 'Historic landmarks, local stories and traditions.', 'icon': 'fa-landmark'},
    {'slug': 'adventure', 'title': 'Adventure & Mountain Trips', 'description': 'High mountain scenery and active days out.', 'icon': 'fa-hiking'},
    {'slug': 'beach', 'title': 'Beach & Island Getaways', 'description': 'Coastal breaks, beach time and seaside towns.', 'icon': 'fa-umbrella-beach'},
    {'slug': 'backwaters', 'title': 'Backwater Retreats', 'description': 'Slow journeys through Kerala’s waterways.', 'icon': 'fa-water'},
    {'slug': 'desert', 'title': 'Desert & Royal Journeys', 'description': 'Rajasthan’s forts, bazaars and desert heritage.', 'icon': 'fa-sun'},
]

BOOKING_PACKAGES_BY_DESTINATION = {
    destination: tuple(
        package['name'] for package in TOUR_PACKAGES
        if package['destination'] == destination
    )
    for destination in (state['name'] for state in DESTINATION_STATES)
}
