from person_pb2 import Person

# Create a Person object
p = Person()
p.name = "Alice"
p.age = 30
p.email = "alice@example.com"

# Serialize to binary
data = p.SerializeToString()
print("Serialized bytes:", data)

# Deserialize from binary
p2 = Person()
p2.ParseFromString(data)
print("Deserialized:", p2.name, p2.age, p2.email)
