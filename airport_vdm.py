# ============================================================
#  SE3104 - Formal Methods in Software Engineering
#  Assignment 06  |  VDM to Python Implementation
#  Topic: Airport2 State Machine
# ============================================================
#
#  VDM Types Mapping:
#    Aircraft-set  -->  Python set()
#    Aircraft*     -->  Python list()   (ordered sequence)
#
#  State Variables:
#    permission : set of aircraft that have landing permission
#    landed     : set of aircraft that have already landed
#    circling   : ordered list of aircraft waiting to land
#
#  Invariant (from VDM):
#    1. landed is a subset of permission
#    2. elements of circling are a subset of permission
#    3. circling and landed have NO common aircraft
#    4. circling has no duplicate aircraft (isUnique)
# ============================================================


class Airport:

    # ----------------------------------------------------------
    # Constructor — same as VDM:  init mk-Airport2(p, l, c)
    # p = {} , l = {} , c = []   (all start empty)
    # ----------------------------------------------------------
    def __init__(self):
        self.permission = set()   # Aircraft-set
        self.landed     = set()   # Aircraft-set
        self.circling   = []      # Aircraft* (sequence / ordered list)

    # ----------------------------------------------------------
    # Helper: check that no duplicates exist in circling list
    # VDM: isUnique(seqIn) → true if all elements are different
    # ----------------------------------------------------------
    def is_unique(self, seq):
        return len(seq) == len(set(seq))

    # ----------------------------------------------------------
    # Helper: check the full state invariant at any time
    # ----------------------------------------------------------
    def check_invariant(self):
        assert self.landed.issubset(self.permission),     "Invariant broken: landed not subset of permission"
        assert set(self.circling).issubset(self.permission), "Invariant broken: circling not subset of permission"
        assert set(self.circling).isdisjoint(self.landed),   "Invariant broken: aircraft in both circling and landed"
        assert self.is_unique(self.circling),              "Invariant broken: duplicate aircraft in circling"

    # ==========================================================
    #  GETTER FUNCTIONS (read-only access to state)
    # ==========================================================

    # VDM: getPermission() → returns permission set
    def get_permission(self):
        return self.permission

    # VDM: getLanded() → returns landed set
    def get_landed(self):
        return self.landed

    # VDM: getCircling() → returns circling sequence
    def get_circling(self):
        return self.circling

    # ==========================================================
    #  OPERATION 1: givePermission(craftIn)
    #  Pre:  craftIn NOT already in permission
    #  Post: permission = old_permission ∪ {craftIn}
    # ==========================================================
    def give_permission(self, craft):
        # Pre-condition check
        if craft in self.permission:
            print(f"  [ERROR] '{craft}' already has permission.\n")
            return

        # Operation
        self.permission.add(craft)
        print(f"  [OK] Permission granted to '{craft}'.\n")

        self.check_invariant()

    # ==========================================================
    #  OPERATION 2: allowToCircle(craftIn)
    #  Pre:  craftIn ∈ permission
    #        AND craftIn ∉ elems circling
    #        AND craftIn ∉ landed
    #  Post: circling = old_circling ^ [craftIn]  (append to end)
    # ==========================================================
    def allow_to_circle(self, craft):
        # Pre-condition checks
        if craft not in self.permission:
            print(f"  [ERROR] '{craft}' has no permission to fly here.\n")
            return
        if craft in self.circling:
            print(f"  [ERROR] '{craft}' is already in the circling queue.\n")
            return
        if craft in self.landed:
            print(f"  [ERROR] '{craft}' has already landed.\n")
            return

        # Operation
        self.circling.append(craft)
        print(f"  [OK] '{craft}' added to circling queue. Queue: {self.circling}\n")

        self.check_invariant()

    # ==========================================================
    #  OPERATION 3: recordLanding()
    #  Pre:  circling ≠ []   (queue must not be empty)
    #  Post: landed  = old_landed ∪ { head of circling }
    #        circling = tail of old_circling
    # ==========================================================
    def record_landing(self):
        # Pre-condition check
        if not self.circling:
            print("  [ERROR] No aircraft in the circling queue to land.\n")
            return

        # head of sequence lands first (FIFO order)
        landing_craft = self.circling.pop(0)   # remove from front
        self.landed.add(landing_craft)
        print(f"  [OK] '{landing_craft}' has landed successfully.\n")

        self.check_invariant()

    # ==========================================================
    #  OPERATION 4: recordTakeOff(craftIn)
    #  Pre:  craftIn ∈ landed
    #  Post: landed     = old_landed     \ {craftIn}
    #        permission = old_permission \ {craftIn}
    # ==========================================================
    def record_takeoff(self, craft):
        # Pre-condition check
        if craft not in self.landed:
            print(f"  [ERROR] '{craft}' is not in the landed set.\n")
            return

        # Operation
        self.landed.remove(craft)
        self.permission.remove(craft)
        print(f"  [OK] '{craft}' has taken off and left the system.\n")

        self.check_invariant()

    # ==========================================================
    #  OPERATION 5: numberWaiting() → total : N
    #  Pre:  TRUE
    #  Post: total = card(permission \ landed)
    # ==========================================================
    def number_waiting(self):
        # aircraft with permission but not yet landed
        waiting = self.permission - self.landed
        return len(waiting)

    # ==========================================================
    #  DISPLAY: show current state
    # ==========================================================
    def show_state(self):
        print("  ── Current Airport State ──────────────────")
        print(f"  Permission set : {self.permission if self.permission else 'Empty'}")
        print(f"  Landed    set  : {self.landed     if self.landed     else 'Empty'}")
        print(f"  Circling queue : {self.circling   if self.circling   else 'Empty'}")
        print(f"  Waiting count  : {self.number_waiting()}")
        print("  ────────────────────────────────────────────\n")


# ==============================================================
#  MAIN PROGRAM — Menu-driven interface
# ==============================================================

def print_menu():
    print("=" * 50)
    print("     Airport Aircraft Tracking System")
    print("=" * 50)
    print("  1. Give Permission to Aircraft")
    print("  2. Allow Aircraft to Circle (join queue)")
    print("  3. Record Landing (next in queue lands)")
    print("  4. Record Take Off")
    print("  5. Show Number of Aircraft Waiting")
    print("  6. Show Current Airport State")
    print("  0. Exit")
    print("=" * 50)


if __name__ == "__main__":

    # VDM init: p={}, l={}, c=[]
    airport = Airport()

    print("\n  Welcome to the Airport VDM Simulation!\n")

    while True:
        print_menu()
        choice = input("  Enter your choice: ").strip()

        if choice == "1":
            craft = input("  Enter aircraft name/ID: ").strip()
            airport.give_permission(craft)

        elif choice == "2":
            craft = input("  Enter aircraft name/ID: ").strip()
            airport.allow_to_circle(craft)

        elif choice == "3":
            airport.record_landing()

        elif choice == "4":
            craft = input("  Enter aircraft name/ID: ").strip()
            airport.record_takeoff(craft)

        elif choice == "5":
            n = airport.number_waiting()
            print(f"  [INFO] Aircraft waiting (have permission, not yet landed): {n}\n")

        elif choice == "6":
            airport.show_state()

        elif choice == "0":
            print("\n  Exiting simulation. Goodbye!\n")
            break

        else:
            print("  [ERROR] Invalid choice. Please enter 0-6.\n")
