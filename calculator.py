def calculate_footprint(transport_km, electricity_kwh, meat_meals):
    TRANSPORT_FACTOR = 0.12      # CO2 per km
    ELECTRICITY_FACTOR = 0.7     # CO2 per kWh
    MEAT_FACTOR = 5.0            # CO2 per meal

    total = (
        transport_km * TRANSPORT_FACTOR +
        electricity_kwh * ELECTRICITY_FACTOR +
        meat_meals * MEAT_FACTOR
    )
    return round(total, 2)
