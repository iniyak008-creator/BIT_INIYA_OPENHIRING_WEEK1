integer_value = 25
float_value = 82.5
string_value = "Python"
bool_value = True
list_value = [10, 20, 30]
tuple_value = (10, 20, 30)
set_value = {10, 20, 30}
dict_value = {"subject": "Python", "level": "Beginner"}
for label, value in [("int", integer_value), ("float", float_value), ("str", string_value), ("bool", bool_value), ("list", list_value), ("tuple", tuple_value), ("set", set_value), ("dict", dict_value)]:
    print(label, "=", value, "| type:", type(value).__name__)
