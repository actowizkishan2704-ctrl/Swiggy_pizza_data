import json


with open(r"C:\Users\kishan.prajapati\Downloads\keyword-pizza-swiggy.json", "r", encoding='utf-8') as f:
  data = json.load(f)
  cards = data['data']['cards'][1]['groupedCard']['cardGroupMap']['DISH']['cards']
  pizzas = []
  restaurant=[]
  img_url=[]
  price=[]
  ratings=[]
  final_price=[]
  discount=[]
  isveg=[]
  rating_count=[]
  restaurant_site=[]
  restaurant_address=[]
  restaurant_avg_rating=[]
  delivery_time=[]
  min_time=[]
  max_time=[]
  offer=[]

  for i in range(1, len(cards)):
    pizzas.append(cards[i]['card']['card']['info']['name'])
    restaurant.append(cards[i]['card']['card']['restaurant']['info']['name'])
    img_url.append(cards[i]['card']['card']['info'].get('imageId',''))
    price.append(cards[i]['card']['card']['info']['price'])
    final_price.append(cards[i]['card']['card']['info'].get('finalPrice',0))
    ratings.append(cards[i]['card']['card']['info']['ratings']['aggregatedRating'].get('rating',0))
    isveg.append(cards[i]['card']['card']['info'].get('isveg',0))
    rating_count.append(cards[i]['card']['card']['info']['ratings']['aggregatedRating'].get('ratingCount',0))
    restaurant_site.append(cards[i]['card']['card']['restaurant']['info']['id'])
    restaurant_address.append(cards[i]['card']['card']['restaurant']['info']['address'])
    restaurant_avg_rating.append(cards[i]['card']['card']['restaurant']['info']['avgRating'])
    offer.append(cards[i]['card']['card']['info'].get('offerTags',{"title":"no offer avilable"}))
    delivery_time.append(cards[i]['card']['card']['restaurant']['info']['sla']['deliveryTime'])
    min_time.append(cards[i]['card']['card']['restaurant']['info']['sla']['minDeliveryTime'])
    max_time.append(cards[i]['card']['card']['restaurant']['info']['sla']['maxDeliveryTime'])
    
    
    
restaurant_with_pizz=[]
for i in range(len(pizzas)):
    restaurant_with_pizz.append({"restaurantname":restaurant[i],"itemname":pizzas[i],
                                 "image":"https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto,h_600/"+ img_url[i],
                                 "price":float(price[i]/100),
                                 "final_price":float(final_price[i]/100) if final_price[i] > 0 else float(price[i]/100),
                                 "ratings":float(ratings[i]),
                                 "isveg":bool(isveg[i]),
                                 "discount":float(float(price[i]/100)-float(final_price[i]/100)) if final_price[i]>0.0 else float(0),
                                 "rating_count":rating_count[i],
                                 "offer":offer[i],
                                 "restaurant_site":f"https://www.swiggy.com/city/ahmedabad/{restaurant[i].lower().replace(' ', '-')}-rest{restaurant_site[i]}",
                                 "restaurant_address":restaurant_address[i],
                                 "restaurant_avg_rating":restaurant_avg_rating[i]

                                 })

print(restaurant_with_pizz)
print(i)

#convert json file
with open('swiggy_data.json', 'w', errors='ignore') as f:
  json.dump(restaurant_with_pizz, f, indent=4)


