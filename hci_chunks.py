import pyactr as actr
actr.chunktype("user", "name experience device")
actr.chunktype("interface", "name complexity usability_score")
actr.chunktype("task", "name estimated_time difficulty")

user1 = actr.makechunk(
    typename="user",
    name="Mohammed",
    experience="intermediate",
    device="laptop"
)

interface1 = actr.makechunk(
    typename="interface",
    name="Mobile App Menu",
    complexity="low",
    usability_score="8.5"
)

task1 = actr.makechunk(
    typename="task",
    name="Select Payment Method",
    estimated_time="4 seconds",
    difficulty="medium"
)

print("Chunks created:")
print(user1)
print(interface1)
print(task1)

actr.chunktype("person_skill", "name skill_level interface_familiarity")

model = actr.ACTRModel()

model.decmem.add(actr.makechunk(
    typename="person_skill",
    name="Alice",
    skill_level="expert",
    interface_familiarity="high"
))

model.decmem.add(actr.makechunk(
    typename="person_skill",
    name="Bob",
    skill_level="beginner",
    interface_familiarity="low"
))

model.decmem.add(actr.makechunk(
    typename="person_skill",
    name="Sara",
    skill_level="intermediate",
    interface_familiarity="medium"
))

model.decmem.add(actr.makechunk(
    typename="person_skill",
    name="Omar",
    skill_level="expert",
    interface_familiarity="high"
))

model.decmem.add(actr.makechunk(
    typename="person_skill",
    name="Layla",
    skill_level="beginner",
    interface_familiarity="low"
))

model.decmem.add(actr.makechunk(
    typename="person_skill",
    name="Youssef",
    skill_level="intermediate",
    interface_familiarity="high"
))

print("Declarative memory contents:")
for chunk in model.decmem:
    print(chunk)