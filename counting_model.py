import pyactr as actr
import simpy
import re

actr.chunktype("count_order", "first second")
actr.chunktype("count_from", "start end count")

counting = actr.ACTRModel()
dm = counting.decmem

for i in range(1, 11):
    dm.add(actr.makechunk(
        typename="count_order",
        first=i,
        second=i + 1
    ))

counting.goal.add(actr.makechunk(
    typename="count_from",
    start=1,
    end=10,
    count=1
))

counting.productionstring(name="count_up", string="""
    =g>
        isa     count_from
        count   =n
        end     ~=n
    ?retrieval>
        buffer  empty
==>
    =g>
        isa     count_from
    +retrieval>
        isa     count_order
        first   =n
""")

counting.productionstring(name="update_count", string="""
    =g>
        isa     count_from
        count   =n
    =retrieval>
        isa     count_order
        first   =n
        second  =next
==>
    =g>
        isa     count_from
        count   =next
    ~retrieval>
""")

counting.productionstring(name="stop", string="""
    =g>
        isa     count_from
        count   =e
        end     =e
==>
    ~g>
""")

print("=" * 45)
print("  ACT-R Counting Model  (1 → 10)")
print("=" * 45)

sim = counting.simulation(trace=False)

prev_count = None
while True:
    try:
        sim.step()
        if counting.goal:
            chunk_str = str(list(counting.goal)[0])
            m = re.search(r'count=\s*(\d+)', chunk_str)
            if m:
                current = int(m.group(1))
                if current != prev_count:
                    print(f"  Counting: {current}")
                    prev_count = current
    except (StopIteration, simpy.core.EmptySchedule):
        break

print("=" * 45)
print("  Done! Counted to 10 successfully.")
print("=" * 45)
