import sys
from dop_file import geocode, get_coordinates, get_address


if len(sys.argv) < 2:
    address_to_find = input("Введите адрес: ")
else:
    address_to_find = " ".join(sys.argv[1:])

toponym = geocode(address_to_find)

if not toponym:
    print("Адрес не найден!")
    sys.exit(1)

lon, lat = get_coordinates(toponym)
address = get_address(toponym)

print(f"Адрес: {address}")
print(f"Координаты: {lon}, {lat}")
print()

district = geocode(f"{lon},{lat}", kind="district")

if not district:
    print("Район не найден!")
    sys.exit(1)

district_name = get_address(district)
print(f"Район: {district_name}")