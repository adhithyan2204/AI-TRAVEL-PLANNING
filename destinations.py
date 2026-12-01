"""Travel knowledge base. To add a destination, copy one entry and edit it.
Prices are approximate (Rs) and should be verified before real travel."""

DESTINATIONS = {
 "Goa": dict(
  attractions="Baga and Calangute beaches for nightlife and water sports, Fort Aguada for sunset views, Basilica of Bom Jesus and Se Cathedral in Old Goa for heritage, Dudhsagar Falls for nature, Palolem beach for a quiet getaway. Water sports cost Rs 500-2000.",
  stay="Budget hostels and guesthouses Rs 600-1500 per night in Anjuna and Palolem, mid-range hotels Rs 2500-5000 in Calangute, luxury resorts Rs 8000+ in South Goa. Book early in December and January.",
  transport="Rent a scooter for Rs 400-500 per day, taxis are costly, Kadamba buses connect towns cheaply. Dabolim and Mopa airports; Madgaon is the main railway station. Meals cost Rs 300-600.",
  tips="Best season is November to February; monsoon has rough seas and many shacks close. Carry a valid licence for scooters, try fish thali and bebinca."),
 "Jaipur": dict(
  attractions="Amber Fort, City Palace, Hawa Mahal, Jantar Mantar, Nahargarh Fort for sunset, Jal Mahal, and Johari and Bapu bazaars for shopping. Monument tickets cost about Rs 300-1000.",
  stay="Budget stays Rs 800-1800 near Bani Park and MI Road, mid-range heritage hotels Rs 3000-6000, palace hotels Rs 15000+. Haveli homestays give an authentic experience.",
  transport="Auto-rickshaws and app cabs are widely available, a full-day sightseeing cab costs Rs 1800-2500. Jaipur Junction station and Sanganer airport. Meals cost Rs 200-500; try dal baati churma.",
  tips="Best season is October to March; summers exceed 40C. Visit Amber Fort early morning, bargain in bazaars, keep two days minimum."),
 "Munnar": dict(
  attractions="Tea plantations and Tea Museum, Eravikulam National Park for Nilgiri tahr, Mattupetty Dam, Echo Point, Top Station viewpoint, Attukal waterfalls. Eravikulam ticket is about Rs 200-400.",
  stay="Homestays Rs 1000-2500, mid-range valley-view resorts Rs 3500-7000, luxury tea-estate resorts Rs 10000+. Weekends and holidays fill quickly.",
  transport="KSRTC buses from Ernakulam and Madurai; nearest railhead Aluva and airport Cochin about 110 km away. Local jeeps and taxis Rs 1500-2500 per day. Meals cost Rs 150-400.",
  tips="Best time is September to March. Mornings are misty and cold, roads are winding so carry motion-sickness tablets, avoid landslide-prone monsoon days."),
 "Alleppey": dict(
  attractions="Backwater houseboat cruise on Vembanad Lake, Alappuzha beach and lighthouse, Marari beach, Krishnapuram Palace, Kuttanad paddy fields, and Nehru Trophy snake boat race in August. Shared canal boat rides cost Rs 400-600.",
  stay="Homestays Rs 1200-3000, lakeside resorts Rs 4000-8000, private houseboats Rs 7000-15000 per night including meals.",
  transport="Alappuzha railway station connects to Chennai and Bengaluru; Cochin airport is about 85 km away. Auto-rickshaws and boats for local travel. Meals Rs 150-400; try karimeen fry.",
  tips="Best season is November to February. Compare houseboat prices before booking, and carry mosquito repellent."),
 "Ooty": dict(
  attractions="Government Botanical Garden, Ooty Lake boating, Doddabetta Peak, Nilgiri Mountain Railway toy train, Rose Garden, Pykara Falls and tea factory visits. Toy train tickets cost Rs 30-500 depending on class.",
  stay="Budget lodges Rs 800-1800, mid-range hotels Rs 2500-5500, cottage resorts Rs 6000-12000.",
  transport="Nearest railhead Mettupalayam with toy train to Ooty; Coimbatore airport about 100 km. Local taxis Rs 1800-2500 per day. Meals Rs 200-450; try homemade chocolates.",
  tips="Best months are March to June and September to November. Pack warm clothes, expect heavy traffic on weekends and in the summer season."),
 "Kodaikanal": dict(
  attractions="Kodai Lake, Coaker's Walk, Pillar Rocks, Guna Caves, Bryant Park, Berijam Lake and Silver Cascade Falls. Most viewpoints cost under Rs 100 to enter.",
  stay="Budget stays Rs 900-2000, mid-range hotels Rs 3000-6000, lake-view resorts Rs 7000-12000.",
  transport="Nearest railhead Kodai Road; Madurai airport about 120 km. Buses from Madurai, Dindigul and Palani. Local cabs Rs 1500-2200 per day. Meals Rs 150-400.",
  tips="Best time is October to June. Fog can limit views, so go early; avoid heavy monsoon weeks."),
 "Pondicherry": dict(
  attractions="French Quarter heritage streets, Promenade Beach, Auroville and Matrimandir, Paradise Beach by boat, Sri Aurobindo Ashram, Basilica of the Sacred Heart and Serenity Beach for surfing. Most sights are free.",
  stay="Budget guesthouses Rs 1000-2000, heritage boutique hotels Rs 3500-8000, beachfront resorts Rs 6000-12000.",
  transport="Rent a bicycle or scooter for Rs 200-500 per day; buses from Chennai take about 3 hours. Nearest major airport is Chennai. Meals Rs 250-600; try French cafes and seafood.",
  tips="Best season is October to March. Alcohol is cheaper here than in neighbouring states, so carry ID, and avoid mid-day heat."),
 "Hampi": dict(
  attractions="Virupaksha Temple, Vittala Temple and stone chariot, Hampi Bazaar, Lotus Mahal, Elephant Stables, Matanga Hill sunrise, and coracle rides on the Tungabhadra. Vittala Temple ticket is about Rs 40.",
  stay="Hostels and guesthouses Rs 500-1500 in Hampi and Virupapuram Gadde, mid-range resorts Rs 3000-6000 in Hosapete.",
  transport="Nearest railhead Hosapete, about 13 km away; Hubballi and Bellary airports are the closest. Rent bicycles or e-bikes for Rs 150-400 per day. Meals Rs 150-400.",
  tips="Best season is October to February; summers are very hot. Start early, carry water and sun protection, and plan two days."),
 "Mysuru": dict(
  attractions="Mysore Palace, Chamundi Hills, Brindavan Gardens, St Philomena's Church, Jaganmohan Palace, Devaraja Market and Mysore Zoo. Palace ticket is about Rs 100.",
  stay="Budget hotels Rs 800-1800, mid-range Rs 2500-5000, heritage palace hotels Rs 9000+.",
  transport="Well connected by train and bus from Bengaluru (about 3 hours). Autos and app cabs within the city. Meals Rs 150-400; try Mysore pak and dosa.",
  tips="Visit during Dasara (September-October) for the grand celebration but book very early. The palace is lit up on Sundays."),
 "Coorg": dict(
  attractions="Abbey Falls, Raja's Seat, Dubare Elephant Camp, Namdroling Monastery at Bylakuppe, Talakaveri, coffee plantation walks and Iruppu Falls. Elephant camp activities cost Rs 100-500.",
  stay="Homestays Rs 1500-3500 on coffee estates, resorts Rs 4000-9000, luxury plantation stays Rs 12000+.",
  transport="Closest railheads Mysuru and Hassan; Mangaluru and Bengaluru airports are the closest. Taxis cost Rs 1800-2800 per day. Meals Rs 200-500; try pandi curry and akki roti.",
  tips="Best season is October to March. Roads are winding, so keep a car for local travel; monsoon brings heavy rain and leeches."),
 "Udaipur": dict(
  attractions="City Palace, Lake Pichola boat ride, Jag Mandir, Saheliyon ki Bari, Sajjangarh Monsoon Palace for sunset, Fateh Sagar Lake and Bagore ki Haveli evening dance show. City Palace ticket is about Rs 300.",
  stay="Budget hostels Rs 700-1500, lake-view heritage hotels Rs 3500-8000, luxury lake palaces Rs 20000+.",
  transport="Maharana Pratap airport and Udaipur City station; autos and app cabs within the city, full-day cab about Rs 1800-2500. Meals Rs 200-600; try dal baati and laal maas.",
  tips="Best season is October to March. Sunset from a lakeside rooftop cafe is a highlight, and a boat ride is best in the evening."),
 "Jaisalmer": dict(
  attractions="Jaisalmer Fort (a living fort), Patwon ki Haveli, Gadisar Lake, Sam Sand Dunes camel safari and desert camp, Kuldhara abandoned village and Bada Bagh cenotaphs. Camel safari costs Rs 500-2000.",
  stay="Budget guesthouses Rs 600-1500, fort-view hotels Rs 2500-6000, desert camps Rs 3000-10000 with dinner and cultural shows.",
  transport="Jaisalmer railway station has trains from Jodhpur and Delhi; Jodhpur is the nearest major airport. Taxis to dunes cost Rs 800-1500. Meals Rs 200-500.",
  tips="Best season is October to February. Desert nights are cold and summers are extremely hot; book camps in advance."),
 "Agra": dict(
  attractions="Taj Mahal (closed on Fridays), Agra Fort, Mehtab Bagh for sunset views of the Taj, Fatehpur Sikri, Itimad-ud-Daulah and Akbar's Tomb at Sikandra. Taj Mahal ticket is about Rs 50-1100 depending on residency.",
  stay="Budget stays Rs 800-1800, mid-range hotels Rs 3000-6000, luxury Rs 12000+.",
  transport="Agra Cantt station is well connected with Delhi (about 2-3 hours by Gatimaan Express or other fast trains). Autos and cabs inside the city. Meals Rs 200-500; try petha and bedai.",
  tips="Best season is October to March. Visit the Taj at sunrise to avoid crowds, and book tickets online."),
 "Delhi": dict(
  attractions="Red Fort, Qutub Minar, India Gate, Humayun's Tomb, Lotus Temple, Akshardham, Chandni Chowk food walk and Lodhi Garden. Monument tickets cost Rs 35-600.",
  stay="Budget stays Rs 1000-2000 in Paharganj, mid-range hotels Rs 3500-7000, luxury Rs 10000+.",
  transport="Delhi Metro is cheap and fast (Rs 10-60 per ride); app cabs and autos are available. IGI airport and New Delhi station are the main hubs. Meals Rs 200-700.",
  tips="Best season is October to March. Summers are very hot, winters can be foggy, and air quality drops after October."),
 "Mumbai": dict(
  attractions="Gateway of India, Marine Drive, Chhatrapati Shivaji Terminus, Elephanta Caves by ferry, Juhu and Girgaon beaches, Colaba Causeway and Sanjay Gandhi National Park. Elephanta ferry costs Rs 200-300.",
  stay="Budget stays Rs 1500-3000, mid-range hotels Rs 4000-8000, luxury Rs 12000+. Stay near Colaba or Churchgate for sightseeing.",
  transport="Local trains are the cheapest way (Rs 5-30), plus Mumbai Metro, BEST buses, app cabs and black-yellow taxis. Meals Rs 150-600; try vada pav and pav bhaji.",
  tips="Best season is November to February. Avoid peak-hour local trains, and note heavy rain from June to September."),
 "Varanasi": dict(
  attractions="Dashashwamedh Ghat Ganga aarti, sunrise boat ride on the Ganges, Kashi Vishwanath Temple, Assi Ghat, Sarnath, Manikarnika Ghat and Banaras Hindu University. Boat rides cost Rs 200-1000.",
  stay="Budget guesthouses Rs 500-1500 near the ghats, mid-range hotels Rs 2500-5500, heritage riverfront hotels Rs 7000+.",
  transport="Varanasi Junction and Lal Bahadur Shastri airport. Narrow lanes near the ghats are best explored on foot, with autos and e-rickshaws elsewhere. Meals Rs 100-400; try kachori sabzi and malaiyo.",
  tips="Best season is October to March. Dress modestly at temples, keep valuables safe in crowds, and wake up early for the sunrise."),
 "Rishikesh": dict(
  attractions="Laxman Jhula and Ram Jhula, Triveni Ghat Ganga aarti, white-water rafting, Beatles Ashram, yoga and meditation centres, Neer Garh waterfall and bungee jumping at Mohan Chatti. Rafting costs about Rs 600-3000.",
  stay="Hostels and ashrams Rs 400-1500, mid-range hotels Rs 2000-5000, riverside resorts Rs 6000-12000.",
  transport="Nearest railhead Haridwar (about 25 km) and Dehradun airport. Local shared autos and taxis. Meals Rs 150-400; the town is mostly vegetarian.",
  tips="Rafting season is September to June, closed in monsoon. Alcohol and non-veg are restricted in the main area; book yoga retreats ahead."),
 "Manali": dict(
  attractions="Solang Valley for adventure sports, Rohtang Pass (permit needed), Atal Tunnel, Hadimba Temple, Old Manali cafes, Jogini Waterfalls and Vashisht hot springs. Paragliding costs about Rs 1500-3500.",
  stay="Hostels Rs 500-1500, mid-range hotels Rs 2500-6000, luxury resorts Rs 8000+.",
  transport="Overnight Volvo buses from Delhi and Chandigarh; nearest airport Bhuntar (Kullu) about 50 km. Local taxis are expensive, so use shared cabs where possible. Meals Rs 200-500.",
  tips="Best season is March to June for sightseeing, December to February for snow. Roads close after heavy snow; check Rohtang permits."),
 "Shimla": dict(
  attractions="The Ridge and Mall Road, Jakhoo Temple, Christ Church, Kufri for snow activities, Viceregal Lodge, Kalka-Shimla toy train and Chail. Toy train tickets cost Rs 50-800.",
  stay="Budget stays Rs 800-1800, mid-range hotels Rs 3000-6500, heritage and luxury Rs 9000+.",
  transport="Kalka-Shimla toy train, buses from Chandigarh (about 4 hours); Chandigarh and Jubarhatti airports. Mall Road is pedestrian only. Meals Rs 200-500.",
  tips="Best season is March to June, snowfall in December-January. Carry warm clothes, and book early for winter weekends."),
 "Darjeeling": dict(
  attractions="Tiger Hill sunrise over Kanchenjunga, Darjeeling Himalayan Railway toy train, tea estates like Happy Valley, Batasia Loop, Peace Pagoda and the Himalayan Mountaineering Institute. Joy ride toy train costs about Rs 1500.",
  stay="Budget stays Rs 800-1800, mid-range hotels Rs 3000-6000, heritage Raj-era hotels Rs 8000+.",
  transport="Nearest railhead New Jalpaiguri and airport Bagdogra, about 3-4 hours by shared jeep or taxi. Shared jeeps are cheap for local travel. Meals Rs 150-400; try momos and Darjeeling tea.",
  tips="Best seasons are March to May and October to November. Mornings can be foggy, so keep buffer days."),
 "Leh Ladakh": dict(
  attractions="Pangong Lake, Nubra Valley with Diskit Monastery and sand dunes, Khardung La, Magnetic Hill, Thiksey and Hemis monasteries, Leh Palace and Shanti Stupa. Inner Line Permits are needed for some areas.",
  stay="Guesthouses Rs 800-2000, mid-range hotels Rs 3000-6500, camps at Pangong or Nubra Rs 2500-6000 per night.",
  transport="Leh airport is the usual entry; Manali-Leh and Srinagar-Leh highways open roughly June to September. Local taxis are fixed-rate and costly (Rs 4000-7000 per day for long trips). Meals Rs 250-600.",
  tips="Best season is June to September. Rest a day or two in Leh for altitude acclimatisation, carry medicines for altitude sickness and book permits in advance."),
 "Andaman": dict(
  attractions="Radhanagar Beach on Havelock Island, scuba diving and snorkelling at Elephant Beach, Cellular Jail light and sound show in Port Blair, Ross Island, Neil Island and Baratang limestone caves. Scuba dive costs about Rs 3500-5500.",
  stay="Budget stays Rs 1200-2500, mid-range hotels and resorts Rs 4000-9000, luxury beach resorts Rs 12000+.",
  transport="Fly to Port Blair from Chennai, Kolkata or Delhi; government and private ferries connect Havelock and Neil Island (Rs 800-1500). Book ferries early. Meals Rs 250-600; seafood is popular.",
  tips="Best season is October to May. Monsoon cancels ferries and water sports, and mobile networks are patchy on islands."),
 "Madurai": dict(
  attractions="Meenakshi Amman Temple, Thirumalai Nayak Palace, Gandhi Memorial Museum, Alagar Kovil, Vandiyur Mariamman Teppakulam and the Vaigai Dam. Temple entry is free; special darshan costs about Rs 50-100.",
  stay="Budget lodges Rs 700-1500, mid-range hotels Rs 2000-4500, luxury Rs 6000+.",
  transport="Madurai Junction station and airport; autos and app cabs within the city. Good train links to Chennai (about 8 hours). Meals Rs 100-350; try jigarthanda and kari dosa.",
  tips="Best season is October to March. Dress traditionally at the temple, and visit early to avoid midday heat and crowds."),
 "Kolkata": dict(
  attractions="Victoria Memorial, Howrah Bridge, Dakshineswar Kali Temple, Indian Museum, Park Street, College Street book market, Kumartuli potters' quarter and Eco Park. Victoria Memorial ticket is about Rs 30-500.",
  stay="Budget stays Rs 800-1800, mid-range hotels Rs 3000-6500, heritage and luxury Rs 9000+.",
  transport="Metro, trams and yellow taxis are cheap; Howrah and Sealdah are the main stations, Netaji Subhas Chandra Bose airport for flights. Meals Rs 100-500; try kathi rolls, mishti doi and fish curry.",
  tips="Best season is October to February; Durga Puja (September-October) is spectacular but crowded. Monsoon brings heavy rain."),
}
