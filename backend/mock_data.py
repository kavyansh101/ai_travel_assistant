# Mock Destination and Itinerary Data for Offline/Simulation Mode

DESTINATIONS = {
    "Tokyo": {
        "name": "Tokyo",
        "country": "Japan",
        "vibes": ["Culture/History", "Culinary", "Nightlife"],
        "budgets": ["Moderate", "Luxury", "Ultra-Luxury"],
        "tagline": "A futuristic metropolis where ancient shrines stand alongside neon-lit skyscrapers.",
        "description": "Tokyo offers an ultimate contrast of ultramodern lifestyle and traditional culture. From high-tech dining and robotic shows to serene temple gardens and tea ceremonies, the city has something for every type of traveler.",
        "best_time": "March to May (Cherry Blossom) or September to November (Autumn Leaves)",
        "cuisine": [
            {"name": "Sushi", "desc": "Fresh, raw fish served over vinegared rice (try it at Tsukiji Outer Market)."},
            {"name": "Tonkotsu Ramen", "desc": "Noodles served in a rich, creamy pork bone broth with tender chashu pork."},
            {"name": "Yakitori", "desc": "Grilled chicken skewers, glazed in sweet tare sauce or salt, popular in Izakayas."}
        ],
        "packing": ["Comfortable walking shoes", "Universal power adapter (Type A)", "Pocket Wi-Fi or eSIM", "Modest clothing for shrines"],
        "budget_breakdown": {
            "Accommodation": 40,
            "Dining": 25,
            "Sightseeing": 15,
            "Transport": 20
        },
        "itinerary_3_days": [
            {
                "day": 1,
                "title": "Neon & Shrines in Western Tokyo",
                "activities": [
                    "Morning: Visit the iconic Meiji Jingu Shrine nestled in a dense forest.",
                    "Midday: Walk through Harajuku's quirky Takeshita Street and sample colorful crepes.",
                    "Afternoon: Head to Shibuya to cross the famous Shibuya Crossing and view the Hachiko Statue.",
                    "Evening: Climb up Shibuya Sky for sunset views, followed by dinner in Omoide Yokocho."
                ]
            },
            {
                "day": 2,
                "title": "Ancient History & Electronics",
                "activities": [
                    "Morning: Explore Tokyo's oldest temple, Senso-ji, in historic Asakusa.",
                    "Midday: Take a river cruise down Sumida River to Odaiba Seaside Park.",
                    "Afternoon: Discover geek and tech culture in Akihabara (Electric Town).",
                    "Evening: Enjoy a traditional multi-course Kaiseki dinner in Ginza."
                ]
            },
            {
                "day": 3,
                "title": "Fish Markets & Modern Art",
                "activities": [
                    "Morning: Eat fresh street-food sushi at Tsukiji Outer Market.",
                    "Midday: Explore teamLab Planets - a stunning immersive digital art museum.",
                    "Afternoon: Relax in Shinjuku Gyoen National Garden.",
                    "Evening: Sip drinks at miniature bars in the Shinjuku Golden Gai district."
                ]
            }
        ],
        "itinerary_5_days": [
            {
                "day": 1,
                "title": "Shibuya & Harajuku Exploration",
                "activities": [
                    "Morning: Visit Meiji Jingu Shrine and stroll Yoyogi Park.",
                    "Midday: Shop and sightsee along Takeshita Street and Omotesando.",
                    "Afternoon: Shibuya Crossing and Shibuya Sky observation deck.",
                    "Evening: Sushi dinner in Shibuya."
                ]
            },
            {
                "day": 2,
                "title": "Historic Asakusa & Geeky Akihabara",
                "activities": [
                    "Morning: Senso-ji Temple and Nakamise Shopping Street.",
                    "Midday: Akihabara electronics, anime stores, and themed cafes.",
                    "Afternoon: Walk through Ueno Park and visit the Tokyo National Museum.",
                    "Evening: Yakitori and craft beer in Ameyoko Market alleys."
                ]
            },
            {
                "day": 3,
                "title": "Future Tech & Art in Odaiba",
                "activities": [
                    "Morning: Tsukiji Outer Market tasting tour.",
                    "Midday: teamLab Planets digital art experience in Toyosu.",
                    "Afternoon: Travel to Odaiba, view the giant Gundam statue, and enjoy beach views.",
                    "Evening: Teppanyaki dinner overlooking the Rainbow Bridge."
                ]
            },
            {
                "day": 4,
                "title": "Day Trip to Mount Fuji (Hakone)",
                "activities": [
                    "Morning: Take the Romancecar express train to Hakone.",
                    "Midday: Ride the Hakone Ropeway and sail in a pirate ship on Lake Ashi (Mt. Fuji views).",
                    "Afternoon: Relax in an outdoor Onsen (hot spring) bath.",
                    "Evening: Return to Tokyo and experience nightlife in Roppongi."
                ]
            },
            {
                "day": 5,
                "title": "Imperial Palace & Ginza Luxury",
                "activities": [
                    "Morning: Walk around the Imperial Palace East Gardens.",
                    "Midday: Luxury window shopping and afternoon tea in Ginza.",
                    "Afternoon: Explore the trendy neighborhoods of Nakameguro and Daikanyama.",
                    "Evening: Farewell dinner at a Michelin-starred ramen or sushi restaurant."
                ]
            }
        ]
    },
    "Paris": {
        "name": "Paris",
        "country": "France",
        "vibes": ["Culture/History", "Culinary", "Beach/Relaxation"], # Paris Plages relaxation
        "budgets": ["Moderate", "Luxury", "Ultra-Luxury"],
        "tagline": "The City of Light, romance, fashion, and unparalleled culinary arts.",
        "description": "Paris is a global center for art, fashion, gastronomy, and culture. Its 19th-century cityscape is crisscrossed by wide boulevards and the River Seine, offering landmarks like the Eiffel Tower and the Gothic Notre-Dame cathedral.",
        "best_time": "April to June or September to November",
        "cuisine": [
            {"name": "Croissants & Baguettes", "desc": "Flaky, buttery pastries freshly baked in a local Boulangerie."},
            {"name": "Duck Confit", "desc": "Slow-cooked duck leg in its own fat, resulting in incredibly tender meat and crispy skin."},
            {"name": "Macarons", "desc": "Delicate meringue-based sandwich cookies with sweet cream filling (try Pierre Hermé)."}
        ],
        "packing": ["Stylish but comfortable footwear", "Light scarf or jacket", "Reusable water bottle", "Crossbody bag (to prevent pickpocketing)"],
        "budget_breakdown": {
            "Accommodation": 45,
            "Dining": 30,
            "Sightseeing": 15,
            "Transport": 10
        },
        "itinerary_3_days": [
            {
                "day": 1,
                "title": "Iconic Paris & The Seine",
                "activities": [
                    "Morning: Arrive and climb the Eiffel Tower for panoramic views.",
                    "Midday: Stroll down the Champs-Élysées to the Arc de Triomphe.",
                    "Afternoon: Walk through the Tuileries Garden to the Louvre Museum.",
                    "Evening: Relax on a sunset Seine River cruise with wine tasting."
                ]
            },
            {
                "day": 2,
                "title": "Bohemian Art & Cathedral Vibe",
                "activities": [
                    "Morning: Explore the charming hilltop neighborhood of Montmartre and Sacré-Cœur Basilica.",
                    "Midday: Watch artists paint at Place du Tertre and enjoy a French bistro lunch.",
                    "Afternoon: See Gothic architecture on Île de la Cité (Notre-Dame cathedral exterior and Sainte-Chapelle).",
                    "Evening: Have dinner in the lively Latin Quarter."
                ]
            },
            {
                "day": 3,
                "title": "Royal Palace & Chic Boutiques",
                "activities": [
                    "Morning: Visit the magnificent Palace of Versailles (short train ride).",
                    "Midday: Stroll the palace's spectacular manicured gardens and Hall of Mirrors.",
                    "Afternoon: Return to Paris and shop in the trendy Le Marais district.",
                    "Evening: Farewell dinner at a historic French brassiere (e.g., Bouillon Chartier)."
                ]
            }
        ],
        "itinerary_5_days": [
            {
                "day": 1,
                "title": "Eiffel Tower & The River Seine",
                "activities": [
                    "Morning: View Eiffel Tower from Trocadéro Gardens and ascend the tower.",
                    "Midday: Walk along the Seine banks, checking out book stalls (Bouquinistes).",
                    "Afternoon: Visit the Musée de l'Orangerie to see Monet's Water Lilies.",
                    "Evening: Traditional French dinner in Saint-Germain-des-Prés."
                ]
            },
            {
                "day": 2,
                "title": "Artistic Masterpieces & Montmartre",
                "activities": [
                    "Morning: Beat the crowds at the Louvre Museum (see Mona Lisa & Venus de Milo).",
                    "Midday: Stroll the Palais-Royal courtyards.",
                    "Afternoon: Take a funicular or walk up Montmartre, exploring winding historic paths.",
                    "Evening: Watch a cabaret show at the Moulin Rouge or enjoy cozy live jazz."
                ]
            },
            {
                "day": 3,
                "title": "Palace of Versailles Grandeur",
                "activities": [
                    "Morning: Catch the RER C train to Versailles.",
                    "Midday: Tour the Chateau, gardens, and the estate of Marie Antoinette.",
                    "Afternoon: Picnic by the Grand Canal in Versailles park.",
                    "Evening: Return to Paris; dine at a cozy bistro in Le Marais."
                ]
            },
            {
                "day": 4,
                "title": "Orsay Museum & Saint-Germain",
                "activities": [
                    "Morning: Discover Impressionist art at the beautiful Musee d'Orsay.",
                    "Midday: Walk through Luxembourg Gardens and enjoy a coffee at Café de Flore.",
                    "Afternoon: Visit the Panthéon and explore the historic Latin Quarter.",
                    "Evening: Gourmet French food tour tasting cheeses, chocolates, and wines."
                ]
            },
            {
                "day": 5,
                "title": "Chic Marais & Opera Garnier",
                "activities": [
                    "Morning: Visit the stunning Palais Garnier (Paris Opera House).",
                    "Midday: Stroll the symmetric Place des Vosges, the oldest planned square in Paris.",
                    "Afternoon: Last-minute souvenir shopping at Galeries Lafayette (visit the rooftop deck for views).",
                    "Evening: Indulge in a premium multi-course dinner overlooking Paris."
                ]
            }
        ]
    },
    "Bali": {
        "name": "Bali",
        "country": "Indonesia",
        "vibes": ["Beach/Relaxation", "Nature/Eco-tourism", "Culture/History"],
        "budgets": ["Backpacker", "Moderate", "Luxury"],
        "tagline": "The Island of the Gods, featuring forested volcanic mountains, iconic rice paddies, and beaches.",
        "description": "Bali is a tropical paradise offering beaches, surfing, diving, and an exotic cultural heritage. Ubud is the cultural heart with shrines, forests, and yoga retreats, while the coast offers vibrant beach clubs and luxury resorts.",
        "best_time": "April to October (Dry season)",
        "cuisine": [
            {"name": "Nasi Goreng", "desc": "Indonesian fried rice seasoned with sweet soy sauce, served with an egg, chicken, and crackers."},
            {"name": "Babi Guling", "desc": "Balinese spit-roasted suckling pig, famous for its crispy skin and aromatic spice stuffing."},
            {"name": "Sate Lilit", "desc": "Minced fish or chicken wrapped around lemongrass skewers and grilled over charcoal."}
        ],
        "packing": ["Lightweight beachwear", "Insect repellent", "Sandal/flip-flops", "Sarong for entering Hindu temples"],
        "budget_breakdown": {
            "Accommodation": 35,
            "Dining": 30,
            "Sightseeing": 20,
            "Transport": 15
        },
        "itinerary_3_days": [
            {
                "day": 1,
                "title": "Culture & Forests in Ubud",
                "activities": [
                    "Morning: Walk through the sacred Ubud Monkey Forest.",
                    "Midday: Stroll Tegalalang Rice Terraces and take a swing over the valley.",
                    "Afternoon: Explore the Ubud Royal Palace and local traditional art market.",
                    "Evening: Watch a traditional Kecak Fire Dance performance at a local temple."
                ]
            },
            {
                "day": 2,
                "title": "Volcano Sunrise & Waterfalls",
                "activities": [
                    "Early Morning (3 AM): Mount Batur sunrise trek (or view from Kintamani overlook if not hiking).",
                    "Midday: Visit the holy water temple, Tirta Empul, for a purification ritual.",
                    "Afternoon: Cool off at the scenic Tegenungan Waterfall.",
                    "Evening: Relax with a traditional Balinese massage at an Ubud spa."
                ]
            },
            {
                "day": 3,
                "title": "Cliffs & Sunsets in Uluwatu",
                "activities": [
                    "Morning: Travel south to Uluwatu Temple perched on a sheer cliff face.",
                    "Midday: Swim and relax at Padang Padang Beach or Bingin Beach.",
                    "Afternoon: Visit a luxury cliffside beach club (like Savaya or Single Fin).",
                    "Evening: Enjoy a candlelit seafood dinner on the sand at Jimbaran Bay."
                ]
            }
        ],
        "itinerary_5_days": [
            {
                "day": 1,
                "title": "Welcome to Seminyak & Canggu",
                "activities": [
                    "Morning: Check-in and enjoy beach vibes in Canggu.",
                    "Midday: Stroll Seminyak boutique shops and galleries.",
                    "Afternoon: Catch sunset at the famous offshore temple, Tanah Lot.",
                    "Evening: Tapas and drinks at a vibrant beach club (e.g., Potato Head)."
                ]
            },
            {
                "day": 2,
                "title": "Ubud Culture & Sacred Spots",
                "activities": [
                    "Morning: Hike Campuhan Ridge Walk at sunrise.",
                    "Midday: Ubud Monkey Forest and local organic lunch.",
                    "Afternoon: Explore Goa Gajah (Elephant Cave) temple sanctuary.",
                    "Evening: Fine-dining organic dinner at Locavore or Hujan Locale."
                ]
            },
            {
                "day": 3,
                "title": "Waterfalls & Rice Terraces",
                "activities": [
                    "Morning: Visit Leke Leke or Nungnung Waterfall in the lush jungle.",
                    "Midday: Walk through Jatiluwih Rice Terraces (UNESCO world heritage site).",
                    "Afternoon: Visit Ulun Danu Beratan Temple on Lake Bratan.",
                    "Evening: Return to Ubud; local warung dinner (Sate Lilit and Nasi Campur)."
                ]
            },
            {
                "day": 4,
                "title": "Nusa Penida Day Trip",
                "activities": [
                    "Morning: Take a speed boat from Sanur to Nusa Penida island.",
                    "Midday: Marvel at the T-Rex-shaped Kelingking Beach cliff and Broken Beach.",
                    "Afternoon: Snorkel with manta rays at Crystal Bay.",
                    "Evening: Return to mainland Bali; dinner in Sanur."
                ]
            },
            {
                "day": 5,
                "title": "Uluwatu Cliff Views & Seafood",
                "activities": [
                    "Morning: Rest and enjoy a yoga class or surfing lesson.",
                    "Midday: Head to Uluwatu's hidden beaches.",
                    "Afternoon: Visit Uluwatu Temple and watch the Kecak Dance at sunset.",
                    "Evening: Seafood barbecue on Jimbaran Bay beach."
                ]
            }
        ]
    },
    "Patagonia": {
        "name": "Patagonia",
        "country": "Chile & Argentina",
        "vibes": ["Adventure", "Nature/Eco-tourism"],
        "budgets": ["Moderate", "Luxury"],
        "tagline": "The edge of the world, featuring majestic glaciers, granite peaks, and sweeping steppes.",
        "description": "Patagonia is a haven for outdoor enthusiasts. Spanning Chile and Argentina, it encompasses the southern Andes mountains, lakes, fjords, and glaciers, featuring the world-famous Torres del Paine and Los Glaciares National Parks.",
        "best_time": "November to March (Southern Hemisphere Summer)",
        "cuisine": [
            {"name": "Cordero al Palo", "desc": "Patagonian spit-roasted lamb, slow-cooked over an open wood fire for hours until meltingly tender."},
            {"name": "Centolla (King Crab)", "desc": "Sweet, fresh southern king crab caught in the cold sub-Antarctic waters, served with butter."},
            {"name": "Calafate Berry Pie", "desc": "A sweet dessert made from the native Calafate berry - legend says eating it ensures you'll return."}
        ],
        "packing": ["Heavy windproof jacket", "Sturdy waterproof hiking boots", "Thermal layers", "Sunscreen and polarized sunglasses"],
        "budget_breakdown": {
            "Accommodation": 40,
            "Dining": 20,
            "Sightseeing": 25,
            "Transport": 15
        },
        "itinerary_3_days": [
            {
                "day": 1,
                "title": "Perito Moreno Glacier",
                "activities": [
                    "Morning: Travel from El Calafate to Los Glaciares National Park.",
                    "Midday: Walk along the boardwalks facing the massive Perito Moreno Glacier, watching ice calve into the water.",
                    "Afternoon: Take a boat safari close to the 70-meter-tall glacier wall.",
                    "Evening: Return to El Calafate and enjoy local craft beer and Patagonian lamb."
                ]
            },
            {
                "day": 2,
                "title": "Trekking under Mount Fitz Roy",
                "activities": [
                    "Morning: Drive to El Chaltén, the hiking capital of Argentina.",
                    "Midday: Embark on a day hike to Laguna de los Tres for spectacular views of Mount Fitz Roy.",
                    "Afternoon: Picnic at the lagoon overlooking the turquoise glacial lake.",
                    "Evening: Unwind at a cozy microbrewery in El Chaltén."
                ]
            },
            {
                "day": 3,
                "title": "Torres del Paine Highlights",
                "activities": [
                    "Morning: Take a scenic drive into Torres del Paine National Park, Chile.",
                    "Midday: View the dramatic Cuernos del Paine (Paine Horns) from Lake Pehoé.",
                    "Afternoon: Hike to Salto Grande waterfall and view herds of wild guanacos.",
                    "Evening: Relax in a luxury eco-dome lodge inside the park."
                ]
            }
        ],
        "itinerary_5_days": [
            {
                "day": 1,
                "title": "El Calafate & Ice Walking",
                "activities": [
                    "Morning: Fly to El Calafate and check-in.",
                    "Midday: Explore the Glaciarium museum to learn about the ice fields.",
                    "Afternoon: Stroll Laguna Nimez Reserve to see flamingos.",
                    "Evening: Dinner featuring Argentine steak and Malbec wine."
                ]
            },
            {
                "day": 2,
                "title": "Mini-Trekking on Perito Moreno",
                "activities": [
                    "Morning: Transfer to Perito Moreno Glacier.",
                    "Midday: Put on crampons for a 1.5-hour trek directly on top of the glacier ice.",
                    "Afternoon: Toast with whiskey chilled with glacier ice.",
                    "Evening: Return to Calafate for dinner."
                ]
            },
            {
                "day": 3,
                "title": "Chaltén Hiking: Fitz Roy",
                "activities": [
                    "Morning: Take a morning shuttle to El Chaltén.",
                    "Midday: Full-day trek to Laguna Capri or Laguna de los Tres.",
                    "Afternoon: Witness the towering granite peak of Fitz Roy.",
                    "Evening: Return to town and eat a hearty argentine beef stew (Carbonada)."
                ]
            },
            {
                "day": 4,
                "title": "Crossing into Chile: Torres del Paine",
                "activities": [
                    "Morning: Border crossing transfer to Puerto Natales / Torres del Paine.",
                    "Midday: Scenic drive past lakes Nordenskjöld and Sarmiento.",
                    "Afternoon: Boat ride on Lake Grey to see the massive Grey Glacier icebergs.",
                    "Evening: Stay in a fjord-side hotel in Puerto Natales."
                ]
            },
            {
                "day": 5,
                "title": "French Valley Hike & Farewell",
                "activities": [
                    "Morning: Hike to the Mirador Cuernos for spectacular views.",
                    "Midday: Enjoy a picnic lunch surrounded by granite cliffs and hanging glaciers.",
                    "Afternoon: Drive back to Punta Arenas or Calafate for departures.",
                    "Evening: Farewell dinner in Puerto Natales."
                ]
            }
        ]
    },
    "Costa Rica": {
        "name": "Costa Rica",
        "country": "Costa Rica",
        "vibes": ["Nature/Eco-tourism", "Adventure", "Beach/Relaxation"],
        "budgets": ["Backpacker", "Moderate", "Luxury"],
        "tagline": "Pura Vida! A biodiversity hotspot with lush rainforests, volcanoes, and pristine coasts.",
        "description": "Costa Rica is a rugged, rainforested Central American country with coastlines on the Caribbean and Pacific. Known for its beaches, volcanoes, and biodiversity, roughly a quarter of its area is protected jungle, teeming with wildlife like spider monkeys and quetzal birds.",
        "best_time": "December to April (Dry season)",
        "cuisine": [
            {"name": "Gallo Pinto", "desc": "Traditional breakfast dish of rice and black beans sautéed with onions, peppers, and Lizano sauce, served with eggs and plantains."},
            {"name": "Casado", "desc": "A hearty lunch plate featuring rice, beans, plantains, salad, tortilla, and a choice of fish, chicken, or pork."},
            {"name": "Ceviche Tico", "desc": "Fresh sea bass or tilapia cured in lime juice, tossed with red onion, bell peppers, and cilantro."}
        ],
        "packing": ["Waterproof dry bag", "Lightweight rain poncho", "Binoculars for wildlife spotting", "Eco-friendly reef-safe sunscreen"],
        "budget_breakdown": {
            "Accommodation": 35,
            "Dining": 25,
            "Sightseeing": 25,
            "Transport": 15
        },
        "itinerary_3_days": [
            {
                "day": 1,
                "title": "Arenal Volcano & Hot Springs",
                "activities": [
                    "Morning: Travel to La Fortuna, the base of the majestic Arenal Volcano.",
                    "Midday: Hike the Arenal 1968 trail over old lava flows.",
                    "Afternoon: Swim in the refreshing pools at La Fortuna Waterfall.",
                    "Evening: Soak in natural, volcanic-heated hot springs (e.g., Tabacón or Baldi)."
                ]
            },
            {
                "day": 2,
                "title": "Canopy Ziplining & Sloths",
                "activities": [
                    "Morning: Walk across sky-high suspension hanging bridges in the jungle canopy.",
                    "Midday: Experience a thrilling zipline canopy tour, flying above the trees.",
                    "Afternoon: Take a guided sloth-spotting walk in a private reserve.",
                    "Evening: Enjoy a traditional Casado dinner at a local soda (family restaurant)."
                ]
            },
            {
                "day": 3,
                "title": "Manuel Antonio National Park Beaches",
                "activities": [
                    "Morning: Transfer to Manuel Antonio on the Pacific coast.",
                    "Midday: Guided hike in the national park, spotting capuchin monkeys, sloths, and iguanas.",
                    "Afternoon: Swim in the park's pristine, jungle-backed white sand beaches.",
                    "Evening: Sip cocktails at a restaurant built inside an airplane, overlooking a tropical sunset."
                ]
            }
        ],
        "itinerary_5_days": [
            {
                "day": 1,
                "title": "San José to La Fortuna",
                "activities": [
                    "Morning: Fly into San José, take a private shuttle or rental car to La Fortuna.",
                    "Midday: Lunch in the town square of La Fortuna.",
                    "Afternoon: Visit the massive La Fortuna waterfall, hiking down 500 steps to swim.",
                    "Evening: Relax at Tabacon Hot Springs and have dinner."
                ]
            },
            {
                "day": 2,
                "title": "Arenal Volcano & Ziplines",
                "activities": [
                    "Morning: Ziplining and canopy adventure with volcano views.",
                    "Midday: Eco-hike in Arenal Volcano National Park.",
                    "Afternoon: Kayak or paddleboard on Lake Arenal.",
                    "Evening: Traditional Costa Rican buffet dinner."
                ]
            },
            {
                "day": 3,
                "title": "Monteverde Cloud Forest",
                "activities": [
                    "Morning: Take a scenic taxi-boat-taxi crossing Lake Arenal to Monteverde.",
                    "Midday: Walk the hanging bridges of Selvatura Park in the misty cloud forest.",
                    "Afternoon: Guided night tour of the forest to see nocturnal frogs, tarantulas, and sleeping birds.",
                    "Evening: Gastronomic dinner in Santa Elena town."
                ]
            },
            {
                "day": 4,
                "title": "Manuel Antonio Beach & Wildlife",
                "activities": [
                    "Morning: Travel down from the mountains to Manuel Antonio.",
                    "Midday: Check-in and relax at a cliffside pool overlooking the ocean.",
                    "Afternoon: Sea kayaking or catamaran cruise with snorkeling.",
                    "Evening: Dinner at El Avion overlooking the Pacific."
                ]
            },
            {
                "day": 5,
                "title": "Manuel Antonio National Park Hike",
                "activities": [
                    "Morning: Guided walk in the National Park (arrive early at 7 AM).",
                    "Midday: Relax on Playa Manuel Antonio inside the park.",
                    "Afternoon: Head back to San José for your departure flights.",
                    "Evening: Farewell airport dinner."
                ]
            }
        ]
    }
}

def generate_offline_recommendation(vibe: str, budget: str, duration: int) -> dict:
    """
    Selects the best destination based on vibe and budget, returning the mock details.
    """
    selected_dest = None
    
    # Simple matching algorithm
    for dest_id, dest in DESTINATIONS.items():
        vibe_matches = vibe in dest["vibes"]
        budget_matches = budget in dest["budgets"]
        
        if vibe_matches and budget_matches:
            selected_dest = dest
            break
            
    # Fallback to first destination if no perfect match
    if not selected_dest:
        # Try matching vibe only
        for dest_id, dest in DESTINATIONS.items():
            if vibe in dest["vibes"]:
                selected_dest = dest
                break
                
    if not selected_dest:
        selected_dest = DESTINATIONS["Bali"] # Ultimate fallback
        
    # Pick the appropriate itinerary based on duration
    itinerary = selected_dest["itinerary_5_days"] if duration > 3 else selected_dest["itinerary_3_days"]
    
    # Scale budget breakdown values into simulated costs based on duration & budget level
    base_costs = {
        "Backpacker": 50,
        "Moderate": 150,
        "Luxury": 450,
        "Ultra-Luxury": 1200
    }
    
    daily_cost = base_costs.get(budget, 150)
    total_cost = daily_cost * duration
    
    cost_breakdown = {}
    for item, percentage in selected_dest["budget_breakdown"].items():
        cost_breakdown[item] = round(total_cost * (percentage / 100))
        
    return {
        "destination": selected_dest["name"],
        "country": selected_dest["country"],
        "tagline": selected_dest["tagline"],
        "description": selected_dest["description"],
        "best_time": selected_dest["best_time"],
        "cuisine": selected_dest["cuisine"],
        "packing": selected_dest["packing"],
        "total_cost": total_cost,
        "cost_breakdown": cost_breakdown,
        "itinerary": itinerary
    }
