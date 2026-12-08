'''
MASTER_ADMIN_SEED = {
    "full_name": "Lusail Master Admin",
    "phone": "+97450000000",  # Replace with your testing number
    "email": "master.admin@teaworld.local",
    "password_plain": "ChangeMe123!",  # Hash via your PBKDF2 helper in seed logic
    "role": "master_admin",
    "branch_code": "LUSAIL-01",
    "branch_name": "Tea World - Lusail (Al Mirqab Residency, Umm Almaa St)",
    "latitude": 25.4195,
    "longitude": 51.5082,
}
'''

def v(label: str, price: float) -> dict:
    return {"name": label, "price": price}


MENU_SEED = [
    # ==========================================
    # 1. SPECIAL BURGERS (01 - 11)
    # ==========================================
    {"code": "01", "name": "Tea World Burger", "category": "Special Burgers", "variants": [v("Standard", 17.00)]},
    {"code": "02", "name": "Mega Zinker", "category": "Special Burgers", "variants": [v("Standard", 18.00)]},
    {"code": "03", "name": "Italian Spicy Zinker", "category": "Special Burgers", "variants": [v("Standard", 18.00)]},
    {"code": "04", "name": "Spanish Spicy Zinker", "category": "Special Burgers", "variants": [v("Standard", 18.00)]},
    {"code": "05", "name": "Risotto Burger", "category": "Special Burgers", "variants": [v("Standard", 18.00)]},
    {"code": "06", "name": "Peri Burger", "category": "Special Burgers", "variants": [v("Standard", 14.00)]},
    {"code": "07", "name": "Zinker Burger", "category": "Special Burgers", "variants": [v("Standard", 13.00)]},
    {"code": "08", "name": "Metro Mix Burger", "category": "Special Burgers", "variants": [v("Standard", 13.00)]},
    {"code": "09", "name": "Italian Burger", "category": "Special Burgers", "variants": [v("Standard", 13.00)]},
    {"code": "10", "name": "Spanish Burger", "category": "Special Burgers", "variants": [v("Standard", 13.00)]},
    {"code": "11", "name": "Calzoni Burger", "category": "Special Burgers", "variants": [v("Standard", 13.00)]},

    # ==========================================
    # 2. BURGER SANDWICHES (12 - 26)
    # ==========================================
    {"code": "12", "name": "Dynamite Italian", "category": "Burger Sandwiches", "variants": [v("Standard", 15.00)]},
    {"code": "13", "name": "Zinker Sauce Burger", "category": "Burger Sandwiches", "variants": [v("Standard", 15.00)]},
    {"code": "14", "name": "Dynamite Spanish", "category": "Burger Sandwiches", "variants": [v("Standard", 15.00)]},
    {"code": "15", "name": "Double Burger - Chi./ Beef", "category": "Burger Sandwiches", "variants": [v("Standard", 14.00)]},
    {"code": "16", "name": "Burger - Chi./ Beef Without Chips", "category": "Burger Sandwiches", "variants": [v("Chicken", 8.00), v("Beef", 6.00)]},
    {"code": "17", "name": "Veg. Burger", "category": "Burger Sandwiches", "variants": [v("Standard", 8.00)]},
    {"code": "18", "name": "Cheetos Zinker Burger", "category": "Burger Sandwiches", "variants": [v("Standard", 14.00)]},
    {"code": "19", "name": "Khaleej Burger", "category": "Burger Sandwiches", "variants": [v("Standard", 10.00)]},
    {"code": "20", "name": "Prawns Jumbo Burger", "category": "Burger Sandwiches", "variants": [v("Standard", 10.00)]},
    {"code": "21", "name": "Fish Fillet Burger", "category": "Burger Sandwiches", "variants": [v("Standard", 11.00)]},
    {"code": "22", "name": "Tandoori Burger", "category": "Burger Sandwiches", "variants": [v("Standard", 10.00)]},
    {"code": "23", "name": "Nuggets Burger", "category": "Burger Sandwiches", "variants": [v("Standard", 10.00)]},
    {"code": "24", "name": "Chicken Fillet Burger", "category": "Burger Sandwiches", "variants": [v("Standard", 10.00)]},
    {"code": "25", "name": "Chilli Burger", "category": "Burger Sandwiches", "variants": [v("Standard", 12.00)]},
    {"code": "26", "name": "Menter Burger", "category": "Burger Sandwiches", "variants": [v("Standard", 14.00)]},

    # ==========================================
    # 3. COMBO SANDWICHES (27 - 49)
    # ==========================================
    {"code": "27", "name": "Zinker Mathafi Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 15.00)]},
    {"code": "28", "name": "Zinker Turkish Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 15.00)]},
    {"code": "29", "name": "Chicken Philly Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 11.00)]},
    {"code": "30", "name": "Beef Philly Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 13.00)]},
    {"code": "31", "name": "Peri Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 14.00)]},
    {"code": "32", "name": "Metro Mix Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 13.00)]},
    {"code": "33", "name": "Texas Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 13.00)]},
    {"code": "34", "name": "Calzoni Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 13.00)]},
    {"code": "35", "name": "Spanish Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 13.00)]},
    {"code": "36", "name": "Zinker Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 13.00)]},
    {"code": "37", "name": "Fish Zinker Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 14.00)]},
    {"code": "38", "name": "Chi./ Fish Fillet Combo", "category": "Combo Sandwiches", "variants": [v("Chicken", 10.00), v("Fish Fillet", 11.00)]},
    {"code": "39", "name": "Tuna Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 11.00)]},
    {"code": "40", "name": "Hotdog Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 8.00)]},
    {"code": "41", "name": "Egg Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 7.00)]},
    {"code": "42", "name": "Kabab Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 10.00)]},
    {"code": "43", "name": "Vegetable Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 7.00)]},
    {"code": "44", "name": "Chicken 65 Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 11.00)]},
    {"code": "45", "name": "Chicken Tikka Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 10.00)]},
    {"code": "46", "name": "Chi. Nuggets Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 10.00)]},
    {"code": "47", "name": "Falafel Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 8.00)]},
    {"code": "48", "name": "Kofta Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 10.00)]},
    {"code": "49", "name": "Jumbo Prawns Combo", "category": "Combo Sandwiches", "variants": [v("Standard", 10.00)]},

    # ==========================================
    # 4. CLUB MAJLIS (50 - 60)
    # ==========================================
    {"code": "50", "name": "Majlis Club", "category": "Club Majlis", "variants": [v("Regular", 60.00), v("Large", 100.00)]},
    {"code": "51", "name": "Tea World Club", "category": "Club Majlis", "variants": [v("Standard", 40.00)]},
    {"code": "52", "name": "Pistachio Majlis Club", "category": "Club Majlis", "variants": [v("Regular", 60.00), v("Large", 100.00)]},
    {"code": "53", "name": "Normal Club", "category": "Club Majlis", "variants": [v("Standard", 12.00)]},
    {"code": "54", "name": "Calzoni Club", "category": "Club Majlis", "variants": [v("Standard", 16.00)]},
    {"code": "55", "name": "Zinker Club", "category": "Club Majlis", "variants": [v("Standard", 16.00)]},
    {"code": "56", "name": "Peri Club", "category": "Club Majlis", "variants": [v("Standard", 16.00)]},
    {"code": "57", "name": "Lulu Club", "category": "Club Majlis", "variants": [v("Standard", 16.00)]},
    {"code": "58", "name": "Chicken Club", "category": "Club Majlis", "variants": [v("Standard", 13.00)]},
    {"code": "59", "name": "Club Special", "category": "Club Majlis", "variants": [v("Standard", 16.00)]},
    {"code": "60", "name": "Beef Club", "category": "Club Majlis", "variants": [v("Standard", 14.00)]},

    # ==========================================
    # 5. WRAP SANDWICHES (97 - 107)
    # ==========================================
    {"code": "97", "name": "Mathafi Wrap", "category": "Wrap Sandwiches", "variants": [v("Standard", 15.00)]},
    {"code": "98", "name": "Zinker Wrap", "category": "Wrap Sandwiches", "variants": [v("Standard", 13.00)]},
    {"code": "99", "name": "Tea World Sp. Wrap", "category": "Wrap Sandwiches", "variants": [v("Standard", 14.00)]},
    {"code": "100", "name": "Hotdog Wrap", "category": "Wrap Sandwiches", "variants": [v("Standard", 11.00)]},
    {"code": "101", "name": "Chicken Nashif Wrap", "category": "Wrap Sandwiches", "variants": [v("Standard", 11.00)]},
    {"code": "102", "name": "Vegetable Wrap", "category": "Wrap Sandwiches", "variants": [v("Standard", 9.00)]},
    {"code": "103", "name": "Tikka Wrap", "category": "Wrap Sandwiches", "variants": [v("Standard", 13.00)]},
    {"code": "104", "name": "Egg Wrap", "category": "Wrap Sandwiches", "variants": [v("Standard", 9.00)]},
    {"code": "105", "name": "Falafel Wrap", "category": "Wrap Sandwiches", "variants": [v("Standard", 9.00)]},
    {"code": "106", "name": "Spanish Zinker Wrap", "category": "Wrap Sandwiches", "variants": [v("Standard", 14.00)]},
    {"code": "107", "name": "Tuna Wrap", "category": "Wrap Sandwiches", "variants": [v("Standard", 15.00)]},

    # ==========================================
    # 6. PORATTA SANDWICHES (108 - 128)
    # ==========================================
    {"code": "108", "name": "Zinker Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 13.00)]},
    {"code": "109", "name": "Mathafi Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 14.00)]},
    {"code": "110", "name": "Tikka Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 11.00)]},
    {"code": "111", "name": "Tuna Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 12.00)]},
    {"code": "112", "name": "Chicken 65 Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 12.00)]},
    {"code": "113", "name": "Keema Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 5.00)]},
    {"code": "114", "name": "Chi. Nashif Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 5.00)]},
    {"code": "115", "name": "Beef Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 6.00)]},
    {"code": "116", "name": "Hotdog Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 5.00)]},
    {"code": "117", "name": "Liver Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 6.00)]},
    {"code": "118", "name": "Falafel Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 4.00)]},
    {"code": "119", "name": "Egg Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 4.00)]},
    {"code": "120", "name": "Vegetable Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 4.00)]},
    {"code": "121", "name": "Cheese Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 3.00)]},
    {"code": "122", "name": "Oman Chips Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 4.00)]},
    {"code": "123", "name": "Nutella Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 4.00)]},
    {"code": "124", "name": "Honey Banana Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 5.00)]},
    {"code": "125", "name": "Lotus Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 5.00)]},
    {"code": "126", "name": "Peanut Butter Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 4.00)]},
    {"code": "127", "name": "Pistachio Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 5.00)]},
    {"code": "128", "name": "Nutella Banana Poratta", "category": "Poratta Sandwiches", "variants": [v("Standard", 5.00)]},

    # ==========================================
    # 7. POTATO SPECIAL & CLASSICS (129 - 150)
    # ==========================================
    {"code": "129", "name": "Potato Wedges", "category": "Potato Special", "variants": [v("Standard", 12.00)]},
    {"code": "130", "name": "Potato Net", "category": "Potato Special", "variants": [v("Standard", 12.00)]},
    {"code": "131", "name": "Mix Potato", "category": "Potato Special", "variants": [v("Standard", 15.00)]},
    {"code": "132", "name": "Potato Ring", "category": "Potato Special", "variants": [v("Standard", 12.00)]},
    {"code": "133", "name": "French Fries", "category": "Potato Special", "variants": [v("Regular", 6.00), v("Large", 12.00)]},
    {"code": "134", "name": "Spicy French Fries", "category": "Potato Special", "variants": [v("Regular", 8.00), v("Large", 15.00)]},
    {"code": "135", "name": "Cordon Blue", "category": "Potato Special", "variants": [v("Standard", 20.00)]},
    {"code": "136", "name": "Potato Wedges Cheese", "category": "Potato Special", "variants": [v("Standard", 15.00)]},
    {"code": "137", "name": "Onion Ring", "category": "Potato Special", "variants": [v("Standard", 12.00)]},
    {"code": "138", "name": "Samosa Plate - Veg./ Chi.", "category": "Potato Special", "variants": [v("Veg", 12.00), v("Chicken", 15.00)]},
    {"code": "139", "name": "Popcorn Mix", "category": "Potato Special", "variants": [v("Regular", 12.00), v("Large", 20.00)]},
    {"code": "140", "name": "Potato Cheese Sauce With Cheetos", "category": "Potato Special", "variants": [v("Standard", 16.00)]},
    {"code": "141", "name": "Zinker Classic", "category": "Classics", "variants": [v("Standard", 13.00)]},
    {"code": "142", "name": "Tikka Classic", "category": "Classics", "variants": [v("Standard", 13.00)]},
    {"code": "143", "name": "Crinkle Fries With Cheese", "category": "Potato Special", "variants": [v("Standard", 16.00)]},
    {"code": "144", "name": "French Fries With Cheese", "category": "Potato Special", "variants": [v("Standard", 16.00)]},
    {"code": "145", "name": "Classic 65", "category": "Classics", "variants": [v("Standard", 13.00)]},
    {"code": "146", "name": "Fillet Classic", "category": "Classics", "variants": [v("Standard", 13.00)]},
    {"code": "147", "name": "Chicken Nuggets", "category": "Potato Special", "variants": [v("Regular", 12.00), v("Large", 20.00)]},
    {"code": "148", "name": "Hotdog Plate", "category": "Potato Special", "variants": [v("Standard", 13.00)]},
    {"code": "149", "name": "Tuna Classic", "category": "Classics", "variants": [v("Standard", 14.00)]},
    {"code": "150", "name": "Italian Classic", "category": "Classics", "variants": [v("Standard", 13.00)]},

    # ==========================================
    # 8. BROASTED CHICKEN (151 - 162)
    # ==========================================
    {"code": "151", "name": "Broasted Meal", "category": "Broasted Chicken", "variants": [v("Standard", 18.00)]},
    {"code": "152", "name": "Chicken Basket", "category": "Broasted Chicken", "variants": [v("Standard", 18.00)]},
    {"code": "153", "name": "Fish Basket", "category": "Broasted Chicken", "variants": [v("Standard", 20.00)]},
    {"code": "154", "name": "Dinner Meal", "category": "Broasted Chicken", "variants": [v("Standard", 19.00)]},
    {"code": "155", "name": "Fish Broasted Meal", "category": "Broasted Chicken", "variants": [v("Standard", 20.00)]},
    {"code": "156", "name": "Wings Meal", "category": "Broasted Chicken", "variants": [v("Standard", 18.00)]},
    {"code": "157", "name": "Snack Meal", "category": "Broasted Chicken", "variants": [v("Standard", 15.00)]},
    {"code": "158", "name": "Jumbo Meal", "category": "Broasted Chicken", "variants": [v("Standard", 35.00)]},
    {"code": "159", "name": "Family Meal", "category": "Broasted Chicken", "variants": [v("Standard", 50.00)]},
    {"code": "160", "name": "Party Meal", "category": "Broasted Chicken", "variants": [v("Standard", 79.00)]},
    {"code": "161", "name": "Majlis Meal", "category": "Broasted Chicken", "variants": [v("Standard", 95.00)]},
    {"code": "162", "name": "Coleslaw", "category": "Broasted Chicken", "variants": [v("Regular", 6.00), v("Large", 10.00)]},

    # ==========================================
    # 9. SPECIAL PASTA, DYNAMITE & KIDS MEAL (163 - 174)
    # ==========================================
    {"code": "163", "name": "Beef Pasta", "category": "Special Pasta", "variants": [v("Standard", 22.00)]},
    {"code": "164", "name": "Chicken Pasta", "category": "Special Pasta", "variants": [v("Standard", 20.00)]},
    {"code": "165", "name": "Mix Pasta", "category": "Special Pasta", "variants": [v("Standard", 24.00)]},
    {"code": "166", "name": "Red Pasta", "category": "Special Pasta", "variants": [v("Standard", 22.00)]},
    {"code": "167", "name": "Dynamite Chicken", "category": "Dynamite", "variants": [v("Standard", 22.00)]},
    {"code": "168", "name": "Chicago Fries", "category": "Dynamite", "variants": [v("Standard", 22.00)]},
    {"code": "169", "name": "Dynamite Shrimps", "category": "Dynamite", "variants": [v("Normal", 22.00), v("Spicy", 22.00)]},
    {"code": "170", "name": "Kids Meal 1", "category": "Kids Meal", "variants": [v("Standard", 18.00)]},
    {"code": "171", "name": "Popcorn", "category": "Kids Meal", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "172", "name": "Kids Meal 2", "category": "Kids Meal", "variants": [v("Standard", 15.00)]},
    {"code": "173", "name": "Kids Meal 3", "category": "Kids Meal", "variants": [v("Standard", 19.00)]},
    {"code": "174", "name": "Kids Meal 4", "category": "Kids Meal", "variants": [v("Standard", 15.00)]},

    # ==========================================
    # 10. SHAWARMA VARIETIES (175 - 185)
    # ==========================================
    {"code": "175", "name": "Shawarma Sandwich", "category": "Shawarma", "variants": [v("Chicken", 7.00), v("Meat", 9.00)]},
    {"code": "176", "name": "Shawarma Sharook", "category": "Shawarma", "variants": [v("Chicken", 12.00), v("Meat", 15.00)]},
    {"code": "177", "name": "Shawarma Plate", "category": "Shawarma", "variants": [v("Chicken", 22.00), v("Meat", 28.00)]},
    {"code": "178", "name": "Mega Shawarma", "category": "Shawarma", "variants": [v("Chicken", 30.00), v("Meat", 36.00)]},
    {"code": "179", "name": "Shawarma Combo - Chi./ Meat", "category": "Shawarma", "variants": [v("Chicken", 12.00), v("Meat", 14.00)]},
    {"code": "180", "name": "Arabic Shawarma - Chi./ Meat", "category": "Shawarma", "variants": [v("Chicken", 17.00), v("Meat", 22.00)]},
    {"code": "181", "name": "Hammous Shawarma - Chi./ Meat", "category": "Shawarma", "variants": [v("Chicken", 20.00), v("Meat", 25.00)]},
    {"code": "182", "name": "Shawarma Club - Chi./ Meat", "category": "Shawarma", "variants": [v("Chicken", 16.00), v("Meat", 18.00)]},
    {"code": "183", "name": "Shawarma Wrap - Chi./ Meat", "category": "Shawarma", "variants": [v("Chicken", 13.00), v("Meat", 15.00)]},
    {"code": "184", "name": "Shawarma Classic - Chi./ Meat", "category": "Shawarma", "variants": [v("Chicken", 13.00), v("Meat", 15.00)]},
    {"code": "185", "name": "Italian Chi. Shawarma With Cheese", "category": "Shawarma", "variants": [v("Chicken", 10.00), v("Meat", 15.00)]},

    # ==========================================
    # 11. SALADS & APPETIZERS (186 - 200)
    # ==========================================
    {"code": "186", "name": "Ezme", "category": "Salads", "variants": [v("Standard", 15.00)]},
    {"code": "187", "name": "Haydari", "category": "Salads", "variants": [v("Standard", 15.00)]},
    {"code": "188", "name": "Mixed Appetizer", "category": "Salads", "variants": [v("Standard", 15.00)]},
    {"code": "189", "name": "Olive Salad", "category": "Salads", "variants": [v("Standard", 15.00)]},
    {"code": "190", "name": "Muhammara", "category": "Salads", "variants": [v("Standard", 20.00)]},
    {"code": "191", "name": "Taboulah", "category": "Salads", "variants": [v("Regular", 15.00), v("Large", 20.00)]},
    {"code": "192", "name": "Baba Ghanoug", "category": "Salads", "variants": [v("Standard", 15.00)]},
    {"code": "193", "name": "Green Salad", "category": "Salads", "variants": [v("Standard", 15.00)]},
    {"code": "194", "name": "Avocado Salad", "category": "Salads", "variants": [v("Standard", 25.00)]},
    {"code": "195", "name": "Fatoush", "category": "Salads", "variants": [v("Standard", 15.00)]},
    {"code": "196", "name": "Greek Salad", "category": "Salads", "variants": [v("Standard", 15.00)]},
    {"code": "197", "name": "Hammous With Meat", "category": "Salads", "variants": [v("Standard", 25.00)]},
    {"code": "198", "name": "Yogurt Cucumber", "category": "Salads", "variants": [v("Standard", 10.00)]},
    {"code": "199", "name": "Hummus", "category": "Salads", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "200", "name": "Garlic Paste", "category": "Salads", "variants": [v("Regular", 7.00), v("Large", 12.00)]},

    # ==========================================
    # 12. GRILL CORNER & TURKISH GRILLS (201 - 223)
    # ==========================================
    {"code": "201", "name": "Special Mix Grill", "category": "Grill Corner", "variants": [v("Regular", 60.00), v("Large", 120.00)]},
    {"code": "202", "name": "Fish Barbeque", "category": "Grill Corner", "variants": [v("As Per Size", 0.00)]},
    {"code": "203", "name": "Chicken Charcoal", "category": "Grill Corner", "variants": [v("Half", 16.00), v("Full", 31.00)]},
    {"code": "204", "name": "Green Chilli Chicken Charcoal", "category": "Grill Corner", "variants": [v("Half", 17.00), v("Full", 32.00)]},
    {"code": "205", "name": "Pepper Chicken Charcoal", "category": "Grill Corner", "variants": [v("Half", 17.00), v("Full", 32.00)]},
    {"code": "206", "name": "Hot & Sour Chicken Charcoal", "category": "Grill Corner", "variants": [v("Half", 17.00), v("Full", 32.00)]},
    {"code": "207", "name": "Chicken Wings", "category": "Turkish Grills", "variants": [v("Standard", 22.00)]},
    {"code": "208", "name": "Chicken Kabab", "category": "Turkish Grills", "variants": [v("Standard", 27.00)]},
    {"code": "209", "name": "Chicken Tikka", "category": "Turkish Grills", "variants": [v("Standard", 27.00)]},
    {"code": "210", "name": "Lamb Chops", "category": "Turkish Grills", "variants": [v("Standard", 35.00)]},
    {"code": "211", "name": "Mutton Kabab", "category": "Turkish Grills", "variants": [v("Standard", 33.00)]},
    {"code": "212", "name": "Mutton Tikka", "category": "Turkish Grills", "variants": [v("Standard", 34.00)]},
    {"code": "213", "name": "Shish Tawook", "category": "Turkish Grills", "variants": [v("Standard", 28.00)]},
    {"code": "214", "name": "Mix Tikka", "category": "Turkish Grills", "variants": [v("Standard", 28.00)]},
    {"code": "215", "name": "Arayes", "category": "Turkish Grills", "variants": [v("Standard", 28.00)]},
    {"code": "216", "name": "Pistachio Kabab", "category": "Turkish Grills", "variants": [v("Standard", 34.00)]},
    {"code": "217", "name": "Shish Tawook Roll", "category": "BBQ Sandwiches", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "218", "name": "Tikka Kabab Roll", "category": "BBQ Sandwiches", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "219", "name": "Meat Kabab Roll", "category": "BBQ Sandwiches", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "220", "name": "Chicken Kofta Roll", "category": "BBQ Sandwiches", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "221", "name": "Chicken Kabab With Rice", "category": "Turkish Grills", "variants": [v("Standard", 25.00)]},
    {"code": "222", "name": "Tikka With Rice", "category": "Turkish Grills", "variants": [v("Standard", 27.00)]},
    {"code": "223", "name": "Chicken Wings With Rice", "category": "Turkish Grills", "variants": [v("Standard", 23.00)]},

    # ==========================================
    # 13. TANDOORI CORNER & BREAD (224 - 256)
    # ==========================================
    {"code": "224", "name": "Tandoori Special Mix", "category": "Tandoori Corner", "variants": [v("Regular", 35.00), v("Large", 50.00)]},
    {"code": "225", "name": "Tandoori Chicken - H/F", "category": "Tandoori Corner", "variants": [v("Half", 17.00), v("Full", 32.00)]},
    {"code": "226", "name": "Zaffran Rice With Tandoori Chicken", "category": "Tandoori Corner", "variants": [v("Standard", 15.00)]},
    {"code": "227", "name": "Butter Rice With Tandoori Chicken", "category": "Tandoori Corner", "variants": [v("Standard", 15.00)]},
    {"code": "228", "name": "Biriyani Rice With Tandoori Chicken", "category": "Tandoori Corner", "variants": [v("Standard", 15.00)]},
    {"code": "229", "name": "Tandoori Chicken Tikka", "category": "Tandoori Corner", "variants": [v("Standard", 16.00)]},
    {"code": "230", "name": "Botti Chicken Tikka", "category": "Tandoori Corner", "variants": [v("Standard", 16.00)]},
    {"code": "231", "name": "Tangdi Kabab", "category": "Tandoori Corner", "variants": [v("Standard", 16.00)]},
    {"code": "232", "name": "Pahadi Chicken Tikka", "category": "Tandoori Corner", "variants": [v("Standard", 16.00)]},
    {"code": "233", "name": "Achari Chicken Tikka", "category": "Tandoori Corner", "variants": [v("Standard", 16.00)]},
    {"code": "234", "name": "Chicken Sheek Kabab", "category": "Tandoori Corner", "variants": [v("Standard", 16.00)]},
    {"code": "235", "name": "Afghani Chicken (H/F)", "category": "Tandoori Corner", "variants": [v("Half", 18.00), v("Full", 34.00)]},
    {"code": "236", "name": "Reshmi Kabab", "category": "Tandoori Corner", "variants": [v("Standard", 16.00)]},
    {"code": "237", "name": "Tandoori Chicken 1 Pc", "category": "Tandoori Corner", "variants": [v("Standard", 12.00)]},
    {"code": "238", "name": "Paneer Tikka", "category": "Tandoori Corner", "variants": [v("Standard", 20.00)]},
    {"code": "239", "name": "Fish Tikka", "category": "Tandoori Corner", "variants": [v("Standard", 20.00)]},
    {"code": "240", "name": "Haryali Fish Tikka", "category": "Tandoori Corner", "variants": [v("Standard", 20.00)]},
    {"code": "241", "name": "Afghan Chicken Tikka", "category": "Tandoori Corner", "variants": [v("Standard", 18.00)]},
    {"code": "242", "name": "Chicken China Town", "category": "Tandoori Corner", "variants": [v("Standard", 18.00)]},
    {"code": "243", "name": "Chandini Chicken Tikka", "category": "Tandoori Corner", "variants": [v("Standard", 17.00)]},
    {"code": "244", "name": "Garlic Chi. Tikka - 8 Pcs", "category": "Tandoori Corner", "variants": [v("Standard", 17.00)]},
    {"code": "245", "name": "Chicken Malai Tikka", "category": "Tandoori Corner", "variants": [v("Standard", 17.00)]},
    {"code": "246", "name": "Mushroom Tikka", "category": "Tandoori Corner", "variants": [v("Standard", 17.00)]},
    {"code": "247", "name": "Cheese Naan", "category": "Bread Varieties", "variants": [v("Standard", 3.00)]},
    {"code": "248", "name": "Phulka - 2 Pcs", "category": "Bread Varieties", "variants": [v("Standard", 3.00)]},
    {"code": "249", "name": "Kulcha", "category": "Bread Varieties", "variants": [v("Standard", 4.00)]},
    {"code": "250", "name": "Tandoor Poratta", "category": "Bread Varieties", "variants": [v("Standard", 3.00)]},
    {"code": "251", "name": "Stuffed Naan Veg.", "category": "Bread Varieties", "variants": [v("Standard", 5.00)]},
    {"code": "252", "name": "Stuffed Naan Chicken", "category": "Bread Varieties", "variants": [v("Standard", 7.00)]},
    {"code": "253", "name": "Plain Nan", "category": "Bread Varieties", "variants": [v("Standard", 2.00)]},
    {"code": "254", "name": "Tandoori Roti", "category": "Bread Varieties", "variants": [v("Standard", 2.00)]},
    {"code": "255", "name": "Garlic Nan", "category": "Bread Varieties", "variants": [v("Standard", 3.00)]},
    {"code": "256", "name": "Butter Nan", "category": "Bread Varieties", "variants": [v("Standard", 3.00)]},

    # ==========================================
    # 14. FLAMING GRILL (257 - 263)
    # ==========================================
    {"code": "257", "name": "Grilled Chicken", "category": "Flaming Grill", "variants": [v("Half", 16.00), v("Full", 30.00)]},
    {"code": "258", "name": "Grill Chicken (Half) With Biriyani Rice", "category": "Flaming Grill", "variants": [v("Standard", 22.00)]},
    {"code": "259", "name": "Grill Chicken (Half) With Bukhari Rice", "category": "Flaming Grill", "variants": [v("Standard", 22.00)]},
    {"code": "260", "name": "Grill Chicken (Half) With Mandi Rice", "category": "Flaming Grill", "variants": [v("Standard", 22.00)]},
    {"code": "261", "name": "BBQ Chicken (Half) With Biriyani Rice", "category": "Flaming Grill", "variants": [v("Standard", 23.00)]},
    {"code": "262", "name": "BBQ Chicken (Half) With Bukhari Rice", "category": "Flaming Grill", "variants": [v("Standard", 23.00)]},
    {"code": "263", "name": "BBQ Chicken (Half) With Mandi Rice", "category": "Flaming Grill", "variants": [v("Standard", 23.00)]},

    # ==========================================
    # 15. BIRYANI HARVEST (264 - 272)
    # ==========================================
    {"code": "264", "name": "Family Biriyani (4 Person + Cola)", "category": "Biriyani", "variants": [v("Chicken", 59.00), v("Mutton", 75.00)]},
    {"code": "265", "name": "Majlis Biriyani (8 Person + Cola)", "category": "Biriyani", "variants": [v("Chicken", 118.00), v("Mutton", 148.00)]},
    {"code": "266", "name": "Hyderabadi Biriyani", "category": "Biriyani", "variants": [v("Chicken", 17.00), v("Mutton", 20.00)]},
    {"code": "267", "name": "Chicken Biriyani", "category": "Biriyani", "variants": [v("Standard", 14.00)]},
    {"code": "268", "name": "Mutton Biriyani", "category": "Biriyani", "variants": [v("Standard", 18.00)]},
    {"code": "269", "name": "Chicken Fry Biriyani", "category": "Biriyani", "variants": [v("Standard", 14.00)]},
    {"code": "270", "name": "Kingfish Biriyani", "category": "Biriyani", "variants": [v("Standard", 17.00)]},
    {"code": "271", "name": "Egg Biriyani", "category": "Biriyani", "variants": [v("Standard", 11.00)]},
    {"code": "272", "name": "Vegetable Biriyani", "category": "Biriyani", "variants": [v("Standard", 11.00)]},

    # ==========================================
    # 16. CHINESE SPECIAL & CHINESE SPECIALS (273 - 327)
    # ==========================================
    {"code": "273", "name": "Chicken Noodles", "category": "Chinese Special", "variants": [v("Standard", 14.00)]},
    {"code": "274", "name": "Chi. Schezwan Triple Rice", "category": "Chinese Special", "variants": [v("Standard", 25.00)]},
    {"code": "275", "name": "Chicken Fried Rice", "category": "Chinese Special", "variants": [v("Standard", 14.00)]},
    {"code": "276", "name": "Egg Fried Rice", "category": "Chinese Special", "variants": [v("Standard", 11.00)]},
    {"code": "277", "name": "Veg. Fried Rice", "category": "Chinese Special", "variants": [v("Standard", 11.00)]},
    {"code": "278", "name": "Mix Fried Rice", "category": "Chinese Special", "variants": [v("Standard", 17.00)]},
    {"code": "279", "name": "Prawns Fried Rice", "category": "Chinese Special", "variants": [v("Standard", 17.00)]},
    {"code": "280", "name": "Singapore Fried Rice", "category": "Chinese Special", "variants": [v("Standard", 16.00)]},
    {"code": "281", "name": "Chi. Schezwan Fried Rice", "category": "Chinese Special", "variants": [v("Standard", 16.00)]},
    {"code": "282", "name": "Beef Fried Rice", "category": "Chinese Special", "variants": [v("Standard", 16.00)]},
    {"code": "283", "name": "Singapore Noodles", "category": "Chinese Special", "variants": [v("Standard", 16.00)]},
    {"code": "284", "name": "Egg Schezwan Fried Rice", "category": "Chinese Special", "variants": [v("Standard", 14.00)]},
    {"code": "285", "name": "Veg. Schezwan Fried Rice", "category": "Chinese Special", "variants": [v("Standard", 14.00)]},
    {"code": "286", "name": "Beef Schezwan Fried Rice", "category": "Chinese Special", "variants": [v("Standard", 18.00)]},
    {"code": "287", "name": "Veg. Triple Rice", "category": "Chinese Special", "variants": [v("Standard", 22.00)]},
    {"code": "288", "name": "Chicken Shanghai Rice", "category": "Chinese Special", "variants": [v("Standard", 16.00)]},
    {"code": "289", "name": "Chicken Hong Kong Rice", "category": "Chinese Special", "variants": [v("Standard", 16.00)]},
    {"code": "290", "name": "Beef Noodles", "category": "Chinese Special", "variants": [v("Standard", 17.00)]},
    {"code": "291", "name": "Beef Schezwan Noodles", "category": "Chinese Special", "variants": [v("Standard", 18.00)]},
    {"code": "292", "name": "Egg Noodles", "category": "Chinese Special", "variants": [v("Standard", 12.00)]},
    {"code": "293", "name": "Seafood Fried Rice", "category": "Chinese Special", "variants": [v("Standard", 20.00)]},
    {"code": "294", "name": "Paneer Fried Rice", "category": "Chinese Special", "variants": [v("Standard", 16.00)]},
    {"code": "295", "name": "Paneer Schezwan Fried Rice", "category": "Chinese Special", "variants": [v("Standard", 18.00)]},
    {"code": "296", "name": "Veg. Noodles", "category": "Chinese Special", "variants": [v("Standard", 12.00)]},
    {"code": "297", "name": "Veg. Schezwan Noodles", "category": "Chinese Special", "variants": [v("Standard", 15.00)]},
    {"code": "298", "name": "Paneer Noodles", "category": "Chinese Special", "variants": [v("Standard", 16.00)]},
    {"code": "299", "name": "Paneer Schezwan Noodles", "category": "Chinese Special", "variants": [v("Standard", 18.00)]},
    {"code": "300", "name": "Seafood Noodles", "category": "Chinese Special", "variants": [v("Standard", 20.00)]},
    {"code": "301", "name": "Sweet & Sour Chicken", "category": "Chinese Special", "variants": [v("Standard", 16.00)]},
    {"code": "302", "name": "Beef Chilli", "category": "Chinese Special", "variants": [v("Standard", 20.00)]},
    {"code": "303", "name": "Mushroom Chilli", "category": "Chinese Special", "variants": [v("Standard", 16.00)]},
    {"code": "304", "name": "Fish 65", "category": "Chinese Special", "variants": [v("Standard", 20.00)]},
    {"code": "305", "name": "Fish Chilli", "category": "Chinese Special", "variants": [v("Standard", 20.00)]},
    {"code": "306", "name": "Fish Manchurian", "category": "Chinese Special", "variants": [v("Standard", 20.00)]},
    {"code": "307", "name": "Hot Garlic Sauce Chicken", "category": "Chinese Special", "variants": [v("Standard", 16.00)]},
    {"code": "308", "name": "Chi. Schezwan Noodles", "category": "Chinese Special", "variants": [v("Standard", 17.00)]},
    {"code": "309", "name": "Mix Noodles", "category": "Chinese Special", "variants": [v("Standard", 17.00)]},
    {"code": "310", "name": "Singapore Chilli Chicken", "category": "Chinese Special", "variants": [v("Standard", 18.00)]},
    {"code": "311", "name": "Chi. Lollipop Schezwan Gravy", "category": "Chinese Special", "variants": [v("Standard", 18.00)]},
    {"code": "312", "name": "Chicken Lollipop", "category": "Chinese Special", "variants": [v("Standard", 15.00)]},
    {"code": "313", "name": "Chicken 75", "category": "Chinese Special", "variants": [v("Standard", 15.00)]},
    {"code": "314", "name": "Chicken Chilli", "category": "Chinese Specials", "variants": [v("Standard", 15.00)]},
    {"code": "315", "name": "Chicken 65", "category": "Chinese Specials", "variants": [v("Standard", 15.00)]},
    {"code": "316", "name": "Chi. Manchurian", "category": "Chinese Specials", "variants": [v("Standard", 15.00)]},
    {"code": "317", "name": "Garlic Chicken", "category": "Chinese Specials", "variants": [v("Standard", 15.00)]},
    {"code": "318", "name": "Ginger Chicken", "category": "Chinese Specials", "variants": [v("Standard", 15.00)]},
    {"code": "319", "name": "Pepper Chicken", "category": "Chinese Specials", "variants": [v("Standard", 15.00)]},
    {"code": "320", "name": "Chicken 777", "category": "Chinese Specials", "variants": [v("Standard", 17.00)]},
    {"code": "321", "name": "Chicken Lemon Sauce", "category": "Chinese Specials", "variants": [v("Standard", 16.00)]},
    {"code": "322", "name": "Oyster Chilli Chicken", "category": "Chinese Specials", "variants": [v("Standard", 16.00)]},
    {"code": "323", "name": "Fish Chilli", "category": "Chinese Specials", "variants": [v("Standard", 20.00)]},
    {"code": "324", "name": "Honey Chilli Chicken", "category": "Chinese Specials", "variants": [v("Standard", 16.00)]},
    {"code": "325", "name": "Gobi Manchurian", "category": "Chinese Specials", "variants": [v("Standard", 15.00)]},
    {"code": "326", "name": "Veg. Manchurian", "category": "Chinese Specials", "variants": [v("Standard", 15.00)]},
    {"code": "327", "name": "Paneer Chilli / Manchurian", "category": "Chinese Specials", "variants": [v("Standard", 20.00)]},

    # ==========================================
    # 17. SOUP (328 - 335)
    # ==========================================
    {"code": "328", "name": "Manchow Soup", "category": "Soup", "variants": [v("Standard", 12.00)]},
    {"code": "329", "name": "Hong Kong Soup", "category": "Soup", "variants": [v("Standard", 10.00)]},
    {"code": "330", "name": "Hot & Sour Soup", "category": "Soup", "variants": [v("Standard", 10.00)]},
    {"code": "331", "name": "Chi. Corn Soup", "category": "Soup", "variants": [v("Standard", 10.00)]},
    {"code": "332", "name": "Seafood Soup", "category": "Soup", "variants": [v("Standard", 12.00)]},
    {"code": "333", "name": "Vegetable Soup", "category": "Soup", "variants": [v("Standard", 10.00)]},
    {"code": "334", "name": "Sweet Corn Soup", "category": "Soup", "variants": [v("Standard", 10.00)]},
    {"code": "335", "name": "Chicken Soup", "category": "Soup", "variants": [v("Standard", 10.00)]},

    # ==========================================
    # 18. HEALTHY JUICES (336 - 346)
    # ==========================================
    {"code": "336", "name": "By Five", "category": "Healthy Juices", "variants": [v("Standard", 15.00)]},
    {"code": "337", "name": "Power Booster", "category": "Healthy Juices", "variants": [v("Standard", 15.00)]},
    {"code": "338", "name": "Pressure Controller", "category": "Healthy Juices", "variants": [v("Standard", 15.00)]},
    {"code": "339", "name": "Iron Booster", "category": "Healthy Juices", "variants": [v("Standard", 15.00)]},
    {"code": "340", "name": "Hangover Cure", "category": "Healthy Juices", "variants": [v("Standard", 15.00)]},
    {"code": "341", "name": "Liver Cure", "category": "Healthy Juices", "variants": [v("Standard", 15.00)]},
    {"code": "342", "name": "Purple Pine", "category": "Healthy Juices", "variants": [v("Standard", 15.00)]},
    {"code": "343", "name": "Juice Salvation", "category": "Healthy Juices", "variants": [v("Standard", 15.00)]},
    {"code": "344", "name": "Anti Oxidant", "category": "Healthy Juices", "variants": [v("Standard", 15.00)]},
    {"code": "345", "name": "Weight Loss", "category": "Healthy Juices", "variants": [v("Standard", 15.00)]},
    {"code": "346", "name": "Vitamin Load", "category": "Healthy Juices", "variants": [v("Standard", 15.00)]},

    # ==========================================
    # 19. FRESH JUICES (347 - 366)
    # ==========================================
    {"code": "347", "name": "Avocado", "category": "Fresh Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "348", "name": "Mango", "category": "Fresh Juices", "variants": [v("Small", 7.00), v("Medium", 12.00), v("Large", 14.00)]},
    {"code": "349", "name": "Sweet Melon", "category": "Fresh Juices", "variants": [v("Small", 7.00), v("Medium", 12.00), v("Large", 14.00)]},
    {"code": "350", "name": "Papaya", "category": "Fresh Juices", "variants": [v("Small", 7.00), v("Medium", 12.00), v("Large", 14.00)]},
    {"code": "351", "name": "Orange", "category": "Fresh Juices", "variants": [v("Small", 7.00), v("Medium", 12.00), v("Large", 14.00)]},
    {"code": "352", "name": "Banana", "category": "Fresh Juices", "variants": [v("Small", 4.00), v("Medium", 7.00), v("Large", 10.00)]},
    {"code": "353", "name": "Kiwi", "category": "Fresh Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "354", "name": "Pomegranate", "category": "Fresh Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "355", "name": "Chikkoo", "category": "Fresh Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "356", "name": "Apple", "category": "Fresh Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "357", "name": "Pineapple", "category": "Fresh Juices", "variants": [v("Small", 7.00), v("Medium", 12.00), v("Large", 14.00)]},
    {"code": "358", "name": "Grape", "category": "Fresh Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "359", "name": "Lemon", "category": "Fresh Juices", "variants": [v("Small", 4.00), v("Medium", 7.00), v("Large", 10.00)]},
    {"code": "360", "name": "Carrot", "category": "Fresh Juices", "variants": [v("Small", 7.00), v("Medium", 12.00), v("Large", 14.00)]},
    {"code": "361", "name": "Strawberry", "category": "Fresh Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "362", "name": "Grapefruit", "category": "Fresh Juices", "variants": [v("Small", 7.00), v("Medium", 12.00), v("Large", 14.00)]},
    {"code": "363", "name": "Lemon Mint", "category": "Fresh Juices", "variants": [v("Small", 5.00), v("Medium", 9.00), v("Large", 12.00)]},
    {"code": "364", "name": "Watermelon", "category": "Fresh Juices", "variants": [v("Small", 5.00), v("Medium", 9.00), v("Large", 12.00)]},
    {"code": "365", "name": "Guava", "category": "Fresh Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "366", "name": "Pineapple Mint", "category": "Fresh Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},

    # ==========================================
    # 20. SPECIAL JUICES (367 - 388)
    # ==========================================
    {"code": "367", "name": "Tea World Sp. Juice", "category": "Special Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "368", "name": "Millenium", "category": "Special Juices", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "369", "name": "Cocktail Mumthaz", "category": "Special Juices", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "370", "name": "Crush Ice Mix", "category": "Special Juices", "variants": [v("Regular", 8.00), v("Large", 12.00)]},
    {"code": "371", "name": "Sharjah Shake", "category": "Special Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "372", "name": "Lexus", "category": "Special Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "373", "name": "Computer", "category": "Special Juices", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "374", "name": "Thabakath", "category": "Special Juices", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "375", "name": "Royal Qatar", "category": "Special Juices", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "376", "name": "Ameera", "category": "Special Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "377", "name": "50 X 50", "category": "Special Juices", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "378", "name": "Splendor", "category": "Special Juices", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "379", "name": "Jazeera", "category": "Special Juices", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "380", "name": "Mango Banana Shikuf", "category": "Special Juices", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "381", "name": "Splash", "category": "Special Juices", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "382", "name": "Abbadi", "category": "Special Juices", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "383", "name": "Galaxy", "category": "Special Juices", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "384", "name": "Corniche", "category": "Special Juices", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "385", "name": "Cocktail", "category": "Special Juices", "variants": [v("Small", 7.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "386", "name": "Abood", "category": "Special Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "387", "name": "Shandoos", "category": "Special Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "388", "name": "Awar Qalb", "category": "Special Juices", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},

    # ==========================================
    # 21. SHAKES, FRUIT BRICKS & FALOODA (389 - 431)
    # ==========================================
    {"code": "389", "name": "Tender Coconut Shake", "category": "Shakes", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "390", "name": "Exotic Blend", "category": "Shakes", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "391", "name": "Arabian Knights", "category": "Shakes", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "392", "name": "Master Blaster", "category": "Shakes", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "393", "name": "Badam Milkshake", "category": "Shakes", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "394", "name": "Dry Fruit Milkshake", "category": "Shakes", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "395", "name": "Avocado Dates", "category": "Shakes", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "396", "name": "Avocado Nuts", "category": "Shakes", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "397", "name": "Dates Milkshake", "category": "Shakes", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "398", "name": "Banana Dates", "category": "Shakes", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "399", "name": "Chikkoo Dates", "category": "Shakes", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "400", "name": "Pista", "category": "Shakes", "variants": [v("Regular", 10.00), v("Large", 15.00)]},
    {"code": "401", "name": "Milk Shake - Vanilla", "category": "Milk Shake", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "402", "name": "Milk Shake - Chocolate", "category": "Milk Shake", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "403", "name": "Milk Shake - Strawberry", "category": "Milk Shake", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "404", "name": "Milk Shake - Mango", "category": "Milk Shake", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 15.00)]},
    {"code": "405", "name": "Proberry", "category": "Milk Shake", "variants": [v("Standard", 15.00)]},
    {"code": "406", "name": "Promango", "category": "Milk Shake", "variants": [v("Standard", 15.00)]},
    {"code": "407", "name": "Prodelight", "category": "Milk Shake", "variants": [v("Standard", 15.00)]},
    {"code": "408", "name": "Pineapple Bricks", "category": "Fruit Bricks", "variants": [v("Small", 12.00), v("Medium", 16.00), v("Large", 20.00)]},
    {"code": "409", "name": "Mango Bricks", "category": "Fruit Bricks", "variants": [v("Small", 12.00), v("Medium", 16.00), v("Large", 20.00)]},
    {"code": "410", "name": "Mix Fruit Bricks", "category": "Fruit Bricks", "variants": [v("Small", 12.00), v("Medium", 16.00), v("Large", 20.00)]},
    {"code": "411", "name": "Kiwi Bricks", "category": "Fruit Bricks", "variants": [v("Small", 12.00), v("Medium", 16.00), v("Large", 20.00)]},
    {"code": "412", "name": "Watermelon Bricks", "category": "Fruit Bricks", "variants": [v("Small", 8.00), v("Medium", 12.00), v("Large", 16.00)]},
    {"code": "413", "name": "Pomegranate Seed", "category": "Fruit Bricks", "variants": [v("Small", 14.00), v("Medium", 18.00), v("Large", 22.00)]},
    {"code": "414", "name": "Kulfi Falooda", "category": "Falooda", "variants": [v("Regular", 13.00), v("Large", 17.00)]},
    {"code": "415", "name": "King Falooda", "category": "Falooda", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "416", "name": "Royal Falooda", "category": "Falooda", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "417", "name": "Mango Falooda", "category": "Falooda", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "418", "name": "Dry Fruit Falooda", "category": "Falooda", "variants": [v("Regular", 13.00), v("Large", 17.00)]},
    {"code": "419", "name": "Falooda", "category": "Falooda", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "420", "name": "Mixed Ice Cream", "category": "Desserts", "variants": [v("Regular", 8.00), v("Large", 12.00)]},
    {"code": "421", "name": "Avil Milk", "category": "Desserts", "variants": [v("Standard", 10.00)]},
    {"code": "422", "name": "Glory", "category": "Desserts", "variants": [v("Standard", 15.00)]},
    {"code": "423", "name": "Strawberry Sundae", "category": "Desserts", "variants": [v("Standard", 15.00)]},
    {"code": "424", "name": "Choc' Nut Sundae", "category": "Desserts", "variants": [v("Standard", 15.00)]},
    {"code": "425", "name": "Crush Milkshake - Kit Kat", "category": "Crush Milkshake", "variants": [v("Small", 12.00), v("Medium", 16.00), v("Large", 20.00)]},
    {"code": "426", "name": "Crush Milkshake - Oreo", "category": "Crush Milkshake", "variants": [v("Small", 12.00), v("Medium", 16.00), v("Large", 20.00)]},
    {"code": "427", "name": "Crush Milkshake - Snickers", "category": "Crush Milkshake", "variants": [v("Small", 12.00), v("Medium", 16.00), v("Large", 20.00)]},
    {"code": "428", "name": "Crush Milkshake - Lotus", "category": "Crush Milkshake", "variants": [v("Small", 12.00), v("Medium", 16.00), v("Large", 20.00)]},
    {"code": "429", "name": "Crush Milkshake - Galaxy", "category": "Crush Milkshake", "variants": [v("Small", 12.00), v("Medium", 16.00), v("Large", 20.00)]},
    {"code": "430", "name": "Crush Milkshake - Nutella", "category": "Crush Milkshake", "variants": [v("Small", 12.00), v("Medium", 16.00), v("Large", 20.00)]},
    {"code": "431", "name": "Crush Milkshake - Bounty", "category": "Crush Milkshake", "variants": [v("Small", 12.00), v("Medium", 16.00), v("Large", 20.00)]},

    # ==========================================
    # 22. SPECIAL DESSERTS, BOTTLE JUICES & MOJITO (432 - 454)
    # ==========================================
    {"code": "432", "name": "Fruit Salad", "category": "Special Desserts", "variants": [v("Regular", 11.00), v("Large", 15.00)]},
    {"code": "433", "name": "Fruit Salad With Ice Cream", "category": "Special Desserts", "variants": [v("Regular", 12.00), v("Large", 16.00)]},
    {"code": "434", "name": "Sp. Fruit Plate", "category": "Special Desserts", "variants": [v("Regular", 20.00), v("Large", 30.00)]},
    {"code": "435", "name": "Bottle Juices (1)", "category": "Bottle Juices", "variants": [v("Regular", 20.00), v("Large", 40.00)]},
    {"code": "436", "name": "Cool Cappuccino Vanilla", "category": "Special Desserts", "variants": [v("Standard", 12.00)]},
    {"code": "437", "name": "Cool Cappuccino Mocha", "category": "Special Desserts", "variants": [v("Standard", 12.00)]},
    {"code": "438", "name": "Cool Cappuccino Caramel", "category": "Special Desserts", "variants": [v("Standard", 12.00)]},
    {"code": "439", "name": "Cool Chocolate", "category": "Special Desserts", "variants": [v("Standard", 12.00)]},
    {"code": "440", "name": "Cool Boost", "category": "Special Desserts", "variants": [v("Standard", 12.00)]},
    {"code": "441", "name": "Cool Horlicks", "category": "Special Desserts", "variants": [v("Standard", 12.00)]},
    {"code": "442", "name": "Cool Karkadi", "category": "Special Desserts", "variants": [v("Standard", 12.00)]},
    {"code": "443", "name": "Cool Coffee", "category": "Special Desserts", "variants": [v("Standard", 12.00)]},
    {"code": "444", "name": "Cool Cornflakes", "category": "Special Desserts", "variants": [v("Standard", 12.00)]},
    {"code": "445", "name": "Cool Cornflakes Chocolate", "category": "Special Desserts", "variants": [v("Standard", 12.00)]},
    {"code": "446", "name": "Lime Soda Salt", "category": "Soda Special", "variants": [v("Standard", 5.00)]},
    {"code": "447", "name": "Soda Sarbath", "category": "Soda Special", "variants": [v("Standard", 7.00)]},
    {"code": "448", "name": "Milk Sarbath", "category": "Soda Special", "variants": [v("Standard", 10.00)]},
    {"code": "449", "name": "Blue Lagoon", "category": "Mojito", "variants": [v("Regular", 12.00), v("Large", 20.00)]},
    {"code": "450", "name": "Blueberry", "category": "Mojito", "variants": [v("Regular", 12.00), v("Large", 20.00)]},
    {"code": "451", "name": "Watermelon", "category": "Mojito", "variants": [v("Regular", 12.00), v("Large", 20.00)]},
    {"code": "452", "name": "Passion Fruit", "category": "Mojito", "variants": [v("Regular", 12.00), v("Large", 20.00)]},
    {"code": "453", "name": "Green Apple", "category": "Mojito", "variants": [v("Regular", 12.00), v("Large", 20.00)]},
    {"code": "454", "name": "Pineapple", "category": "Mojito", "variants": [v("Regular", 12.00), v("Large", 20.00)]},

    # ==========================================
    # 23. TEA, FRESH MILK & SPECIAL DRINKS (455 - 506)
    # ==========================================
    {"code": "455", "name": "Strong Tea", "category": "Tea", "variants": [v("Regular", 1.00), v("Large", 2.00)]},
    {"code": "456", "name": "Lipton Tea", "category": "Tea", "variants": [v("Regular", 1.00), v("Large", 2.00)]},
    {"code": "457", "name": "Black Tea", "category": "Tea", "variants": [v("Regular", 1.00), v("Large", 2.00)]},
    {"code": "458", "name": "Mint Tea", "category": "Tea", "variants": [v("Regular", 1.00), v("Large", 2.00)]},
    {"code": "459", "name": "Green Tea", "category": "Tea", "variants": [v("Regular", 1.00), v("Large", 2.00)]},
    {"code": "460", "name": "Green Tea Twinings", "category": "Tea", "variants": [v("Regular", 2.00), v("Large", 4.00)]},
    {"code": "461", "name": "Maramia Tea", "category": "Tea", "variants": [v("Regular", 2.00), v("Large", 4.00)]},
    {"code": "462", "name": "Zaatar Tea", "category": "Tea", "variants": [v("Regular", 2.00), v("Large", 4.00)]},
    {"code": "463", "name": "Masala Tea", "category": "Tea", "variants": [v("Regular", 2.00), v("Large", 4.00)]},
    {"code": "464", "name": "Cardamom Tea", "category": "Tea", "variants": [v("Regular", 2.00), v("Large", 4.00)]},
    {"code": "465", "name": "Cinnamon Tea", "category": "Tea", "variants": [v("Regular", 2.00), v("Large", 4.00)]},
    {"code": "466", "name": "Hibiscus Tea", "category": "Tea", "variants": [v("Regular", 2.00), v("Large", 4.00)]},
    {"code": "467", "name": "Lemon Tea", "category": "Tea", "variants": [v("Regular", 2.00), v("Large", 4.00)]},
    {"code": "468", "name": "Chamomile Tea", "category": "Tea", "variants": [v("Regular", 2.00), v("Large", 4.00)]},
    {"code": "469", "name": "Anise Tea", "category": "Tea", "variants": [v("Regular", 2.00), v("Large", 4.00)]},
    {"code": "470", "name": "Zaffron Tea", "category": "Tea", "variants": [v("Regular", 2.00), v("Large", 4.00)]},
    {"code": "471", "name": "Rajeem Tea", "category": "Tea", "variants": [v("Regular", 2.00), v("Large", 4.00)]},
    {"code": "472", "name": "Morocco Tea", "category": "Tea", "variants": [v("Regular", 2.00), v("Large", 4.00)]},
    {"code": "473", "name": "Chukku Coffee", "category": "Tea", "variants": [v("Regular", 3.00), v("Large", 5.00)]},
    {"code": "474", "name": "Fresh Milk", "category": "Fresh Milk", "variants": [v("Standard", 4.00)]},
    {"code": "475", "name": "Fresh Milk Tea", "category": "Fresh Milk", "variants": [v("Regular", 2.00), v("Large", 4.00)]},
    {"code": "476", "name": "Fresh Milk Halba", "category": "Fresh Milk", "variants": [v("Regular", 5.00), v("Large", 8.00)]},
    {"code": "477", "name": "Fresh Milk Ginger", "category": "Fresh Milk", "variants": [v("Regular", 5.00), v("Large", 8.00)]},
    {"code": "478", "name": "Fresh Milk Cardamom", "category": "Fresh Milk", "variants": [v("Regular", 6.00), v("Large", 10.00)]},
    {"code": "479", "name": "Fresh Milk Boost", "category": "Fresh Milk", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "480", "name": "Fresh Milk Nescafe Gold", "category": "Fresh Milk", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "481", "name": "Fresh Milk Zaater", "category": "Fresh Milk", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "482", "name": "Fresh Milk Cinnamon", "category": "Fresh Milk", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "483", "name": "Fresh Milk Mint", "category": "Fresh Milk", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "484", "name": "Fresh Milk Maramiya", "category": "Fresh Milk", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "485", "name": "Fresh Milk Chamomile", "category": "Fresh Milk", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "486", "name": "Fresh Milk Anise", "category": "Fresh Milk", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "487", "name": "Fresh Milk Turmeric", "category": "Fresh Milk", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "488", "name": "Fresh Milk Kashmiri Tea", "category": "Fresh Milk", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "489", "name": "Tea World Sp.", "category": "Special Drinks", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "490", "name": "Turkish Coffee", "category": "Special Drinks", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "491", "name": "Arabic Coffee", "category": "Special Drinks", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "492", "name": "Karak Nescafe", "category": "Special Drinks", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "493", "name": "Horlicks", "category": "Special Drinks", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "494", "name": "Maliki Boost", "category": "Special Drinks", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "495", "name": "Maliki Zaffron", "category": "Special Drinks", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "496", "name": "Cappuccino", "category": "Special Drinks", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "497", "name": "Cappuccino Caramel", "category": "Special Drinks", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "498", "name": "Cappuccino Mocha", "category": "Special Drinks", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "499", "name": "Hot Chocolate", "category": "Special Drinks", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "500", "name": "Sahlab Zaffron", "category": "Special Drinks", "variants": [v("Standard", 0.00)]},  # Clipped on edge
    {"code": "501", "name": "Fresh Milk Coffee", "category": "Special Drinks", "variants": [v("Regular", 5.00), v("Large", 8.00)]},
    {"code": "502", "name": "Fresh Milk Zaafran", "category": "Special Drinks", "variants": [v("Standard", 0.00)]},
    {"code": "503", "name": "Sahalab", "category": "Special Drinks", "variants": [v("Standard", 0.00)]},
    {"code": "504", "name": "Mahalabia", "category": "Special Drinks", "variants": [v("Regular", 6.00), v("Large", 10.00)]},
    {"code": "505", "name": "Corn Flakes", "category": "Special Drinks", "variants": [v("Regular", 6.00), v("Large", 10.00)]},
    {"code": "506", "name": "Corn Flakes Chocolate", "category": "Special Drinks", "variants": [v("Regular", 6.00), v("Large", 10.00)]},

    # ==========================================
    # 24. SANDWICHES (507 - 522) — Note: +1 QR Extra Cheese on booklet
    # ==========================================
    {"code": "507", "name": "Cheese Plain", "category": "Sandwiches", "variants": [v("Standard", 3.00)]},
    {"code": "508", "name": "Cheese Craft", "category": "Sandwiches", "variants": [v("Standard", 3.00)]},
    {"code": "509", "name": "Cheese Jam", "category": "Sandwiches", "variants": [v("Standard", 3.00)]},
    {"code": "510", "name": "Cheese Potato", "category": "Sandwiches", "variants": [v("Standard", 3.00)]},
    {"code": "511", "name": "Veg. Mix", "category": "Sandwiches", "variants": [v("Standard", 3.00)]},
    {"code": "512", "name": "Chi. Nashif", "category": "Sandwiches", "variants": [v("Standard", 4.00)]},
    {"code": "513", "name": "Meat Nashif", "category": "Sandwiches", "variants": [v("Standard", 5.00)]},
    {"code": "514", "name": "Keema Sandwich", "category": "Sandwiches", "variants": [v("Standard", 4.00)]},
    {"code": "515", "name": "Omelette Sandwich", "category": "Sandwiches", "variants": [v("Standard", 3.00)]},
    {"code": "516", "name": "Boiled Egg", "category": "Sandwiches", "variants": [v("Standard", 3.00)]},
    {"code": "517", "name": "Chicken Mayonnaise", "category": "Sandwiches", "variants": [v("Standard", 4.00)]},
    {"code": "518", "name": "Chi. Nuggets", "category": "Sandwiches", "variants": [v("Standard", 5.00)]},
    {"code": "519", "name": "Hotdog", "category": "Sandwiches", "variants": [v("Standard", 4.00)]},
    {"code": "520", "name": "Falafel", "category": "Sandwiches", "variants": [v("Standard", 3.00)]},
    {"code": "521", "name": "Falafel Special", "category": "Sandwiches", "variants": [v("Standard", 4.00)]},
    {"code": "522", "name": "Kofta Sandwich", "category": "Sandwiches", "variants": [v("Standard", 5.00)]},
]
