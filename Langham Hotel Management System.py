"""
LANGHAM HOTEL MANAGEMENT SYSTEM
Student ID: 850006163

Implements:
- Task 1 Part A: Menu operations (Add Rooms, Display Rooms, Allocate, De-Allocate, Display Allocations, Billing)
- Task 1 Part B: Save allocations to file, show allocations from file, and backup+clear via save sub-menu
- Task 2: Exception handling for: SyntaxError, ValueError, ZeroDivisionError, IndexError, NameError,
          TypeError, OverflowError, IOError, ImportError, EOFError, FileNotFoundError

Usage:
- Run the script and use the numbered menu (1-9).
- Option 7 (Save) provides a small submenu to Save or Backup & Clear file.
"""

import sys
import math
import datetime
import traceback

STUDENT_ID = "850006163"
DATA_FILENAME = f"LHMS_{STUDENT_ID}.txt"

# In-memory storage
rooms = []         # list of dicts: {'room_id': int, 'type': str, 'rate': float, 'features': [str]}
allocations = {}   # room_id -> {'customer_name', 'nights', 'guests', 'checkin', 'rate'}

# ---------------------------------------------------------------------
# Utility wrappers and helpers (with exception handling)
# ---------------------------------------------------------------------
def safe_input(prompt):
    """Wrapper around input() to catch EOFError and allow graceful continuation."""
    try:
        return input(prompt)
    except EOFError:
        print("\nEOF reached during input. Returning empty string.")
        return ""

def to_int(value_str, field="value"):
    """Convert to int with ValueError handling."""
    try:
        return int(value_str)
    except ValueError:
        raise ValueError(f"Invalid integer for {field}: {value_str!r}")

def to_float(value_str, field="value"):
    """Convert to float with ValueError handling."""
    try:
        return float(value_str)
    except ValueError:
        raise ValueError(f"Invalid number for {field}: {value_str!r}")

def compile_check(code_str):
    """Demonstrate SyntaxError handling by compiling (not executing) user code."""
    try:
        compile(code_str, "<string>", "exec")
        print("Code compiled successfully (no execution performed).")
    except SyntaxError as se:
        print("SyntaxError detected while compiling code:", se)

# ---------------------------------------------------------------------
# Core features mapped to requested menu wording
# ---------------------------------------------------------------------
def add_rooms():
    """Menu 1: Add Rooms"""
    try:
        rid_s = safe_input("Enter Room ID (integer) or press Enter to cancel: ").strip()
        if rid_s == "":
            print("Add Rooms cancelled.")
            return
        room_id = to_int(rid_s, "Room ID")
        if any(r['room_id'] == room_id for r in rooms):
            print(f"Room ID {room_id} already exists. Use a unique ID.")
            return
        rtype = safe_input("Enter Room Type (Single/Double/Suite) [Default: Standard]: ").strip() or "Standard"
        rate_s = safe_input("Enter Nightly Rate (e.g. 120.50) [Default: 0]: ").strip() or "0"
        rate = to_float(rate_s, "Rate")
        features_raw = safe_input("Enter comma-separated features (e.g. TV,AC) or leave blank: ").strip()
        features = [f.strip() for f in features_raw.split(",")] if features_raw else []
        rooms.append({'room_id': room_id, 'type': rtype, 'rate': rate, 'features': features})
        print(f"Room {room_id} added successfully.")
    except ValueError as ve:
        print("ValueError:", ve)
    except Exception as e:
        print("Unexpected error in Add Rooms:", e)
        traceback.print_exc()

def display_rooms():
    """Menu 2: Display Rooms"""
    try:
        if not rooms:
            print("No rooms found.")
            return
        print("\nAvailable Rooms:")
        for r in rooms:
            feats = ", ".join(r['features']) if r['features'] else "None"
            print(f"  Room ID: {r['room_id']} | Type: {r['type']} | Rate: {r['rate']:.2f} | Features: {feats}")
    except Exception as e:
        print("Unexpected error in Display Rooms:", e)
        traceback.print_exc()

def allocate_rooms():
    """Menu 3: Allocate Rooms (book a room for a customer)"""
    try:
        if not rooms:
            print("No rooms available to allocate.")
            return
        rid_s = safe_input("Enter Room ID to allocate or press Enter to cancel: ").strip()
        if rid_s == "":
            print("Allocate Rooms cancelled.")
            return
        room_id = to_int(rid_s, "Room ID")
        room = next((r for r in rooms if r['room_id'] == room_id), None)
        if room is None:
            print(f"Room {room_id} does not exist.")
            return
        if room_id in allocations:
            print(f"Room {room_id} is already allocated.")
            return
        name = safe_input("Enter Customer Name: ").strip()
        if not name:
            print("Allocation needs a customer name. Cancelled.")
            return
        nights = to_int(safe_input("Enter Number of Nights [default 1]: ").strip() or "1", "Nights")
        guests = to_int(safe_input("Enter Number of Guests [default 1]: ").strip() or "1", "Guests")
        checkin = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        allocations[room_id] = {'customer_name': name, 'nights': nights, 'guests': guests, 'checkin': checkin, 'rate': room['rate']}
        print(f"Room {room_id} allocated to {name}.")
    except ValueError as ve:
        print("ValueError:", ve)
    except Exception as e:
        print("Unexpected error in Allocate Rooms:", e)
        traceback.print_exc()

def deallocate_rooms():
    """Menu 4: De-Allocate Rooms (remove allocation without billing)"""
    try:
        if not allocations:
            print("No allocations to de-allocate.")
            return
        rid_s = safe_input("Enter Room ID to de-allocate or press Enter to cancel: ").strip()
        if rid_s == "":
            print("De-Allocate Rooms cancelled.")
            return
        room_id = to_int(rid_s, "Room ID")
        if room_id not in allocations:
            print(f"No allocation found for Room {room_id}.")
            return
        confirm = safe_input(f"Confirm de-allocation of Room {room_id}? (y/N): ").strip().lower()
        if confirm == 'y':
            del allocations[room_id]
            print(f"Room {room_id} de-allocated.")
        else:
            print("De-allocation aborted.")
    except ValueError as ve:
        print("ValueError:", ve)
    except KeyError as ke:
        print("KeyError while de-allocating (unexpected):", ke)
    except Exception as e:
        print("Unexpected error in De-Allocate Rooms:", e)
        traceback.print_exc()

def display_room_allocation_details():
    """Menu 5: Display Room Allocation Details"""
    try:
        if not allocations:
            print("There are no current room allocations.")
            return
        print("\nCurrent Room Allocations:")
        for rid, info in allocations.items():
            print(f"  Room {rid} | Customer: {info['customer_name']} | Nights: {info['nights']} | Guests: {info['guests']} | Check-in: {info['checkin']} | Rate: {info['rate']:.2f}")
    except Exception as e:
        print("Unexpected error in Display Room Allocation Details:", e)
        traceback.print_exc()

def billing():
    """Menu 6: Billing (compute bill and optionally de-allocate)"""
    try:
        if not allocations:
            print("No allocations available for billing.")
            return
        rid_s = safe_input("Enter Room ID for billing or press Enter to cancel: ").strip()
        if rid_s == "":
            print("Billing cancelled.")
            return
        room_id = to_int(rid_s, "Room ID")
        if room_id not in allocations:
            print(f"No allocation for Room {room_id}.")
            return
        info = allocations[room_id]
        nights = info.get('nights', 1)
        rate = info.get('rate', 0.0)
        guests = info.get('guests', 1) or 1
        # Possible ZeroDivisionError guard (if guests == 0)
        try:
            if nights == 0:
                # Intentional demonstration of ZeroDivisionError handling if needed
                raise ZeroDivisionError("Number of nights is zero.")
            total = rate * nights
            per_guest = total / guests
        except ZeroDivisionError as zde:
            print("ZeroDivisionError:", zde)
            total = 0.0
            per_guest = 0.0
        print(f"\nBilling for Room {room_id}:")
        print(f"  Customer: {info['customer_name']}")
        print(f"  Nights: {nights} | Rate/night: {rate:.2f}")
        print(f"  Total: {total:.2f} | Per Guest: {per_guest:.2f}")
        confirm = safe_input("Confirm payment and de-allocate room? (y/N): ").strip().lower()
        if confirm == 'y':
            del allocations[room_id]
            print(f"Payment recorded. Room {room_id} de-allocated.")
        else:
            print("Billing completed. Room remains allocated.")
    except ValueError as ve:
        print("ValueError:", ve)
    except KeyError as ke:
        print("KeyError during billing (unexpected):", ke)
    except Exception as e:
        print("Unexpected error in Billing:", e)
        traceback.print_exc()

# ---------------------------------------------------------------------
# File I/O operations (Save, Show, Backup & Clear as sub-action)
# ---------------------------------------------------------------------
def save_room_allocations_to_file():
    """
    Menu 7: Save the Room Allocations To a File
    Also provides sub-option to Backup & Clear the file (to satisfy assignment backup requirement).
    """
    try:
        print("\nSave Menu:")
        print(" A - Append current allocations to file (LHMS_<StudentID>.txt)")
        print(" B - Backup existing file and clear original (creates backup and truncates main file)")
        print(" C - Cancel and return to main menu")
        sub = safe_input("Choose A/B/C: ").strip().upper()
        if sub == "C" or sub == "":
            print("Save cancelled.")
            return
        if sub == "A":
            try:
                with open(DATA_FILENAME, "a", encoding="utf-8") as f:
                    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    f.write(f"--- Snapshot saved: {now} ---\n")
                    if not allocations:
                        f.write("No allocations.\n")
                    else:
                        for rid, info in allocations.items():
                            f.write(f"Room {rid} | {info['customer_name']} | Nights: {info['nights']} | Guests: {info['guests']} | Checkin: {info['checkin']} | Rate: {info['rate']}\n")
                print(f"Allocations appended to {DATA_FILENAME}.")
            except FileNotFoundError:
                # 'a' mode normally creates file; still catch
                print(f"FileNotFoundError: Could not open {DATA_FILENAME} for appending.")
            except IOError as ioe:
                print("IOError while writing to file:", ioe)
        elif sub == "B":
            # Backup existing file content and then clear original
            try:
                # Read existing content (may raise FileNotFoundError)
                with open(DATA_FILENAME, "r", encoding="utf-8") as f:
                    content = f.read()
            except FileNotFoundError:
                print(f"File {DATA_FILENAME} not found. Nothing to backup. Creating new file and writing snapshot instead.")
                content = ""
            except IOError as ioe:
                print("IOError while reading original file for backup:", ioe)
                return

            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_name = f"LHMS_{STUDENT_ID}_Backup_{timestamp}.txt"
            try:
                with open(backup_name, "a", encoding="utf-8") as bf:
                    bf.write(f"--- Backup created: {datetime.datetime.now().isoformat()} ---\n")
                    bf.write(content)
                    # Also append the current snapshot
                    bf.write("\n--- Appended current snapshot ---\n")
                    if not allocations:
                        bf.write("No allocations.\n")
                    else:
                        for rid, info in allocations.items():
                            bf.write(f"Room {rid} | {info['customer_name']} | Nights: {info['nights']} | Guests: {info['guests']} | Checkin: {info['checkin']} | Rate: {info['rate']}\n")
                print(f"Backup saved to {backup_name}.")
            except IOError as ioe:
                print("IOError while writing backup file:", ioe)
                return

            # Clear the original file
            try:
                with open(DATA_FILENAME, "w", encoding="utf-8") as f:
                    f.write("")  # truncate
                print(f"Original file {DATA_FILENAME} cleared.")
            except IOError as ioe:
                print("IOError while clearing the original file:", ioe)
        else:
            print("Invalid sub-choice for Save Menu.")
    except Exception as e:
        print("Unexpected error in Save operation:", e)
        traceback.print_exc()

def show_room_allocations_from_file():
    """Menu 8: Show the Room Allocations From a File"""
    try:
        try:
            with open(DATA_FILENAME, "r", encoding="utf-8") as f:
                content = f.read()
                print("\n--- File Contents Start ---")
                print(content or "(file is empty)")
                print("--- File Contents End ---\n")
        except FileNotFoundError:
            print(f"FileNotFoundError: {DATA_FILENAME} does not exist. Nothing to show.")
        except IOError as ioe:
            print("IOError while reading file:", ioe)
    except Exception as e:
        print("Unexpected error in Show Room Allocations:", e)
        traceback.print_exc()

# ---------------------------------------------------------------------
# Demo functions to explicitly catch/illustrate required exceptions (Task 2)
# These are used optionally via a hidden command 'D' in the menu for testing.
# ---------------------------------------------------------------------
def demo_value_error():
    try:
        _ = to_int("not_an_int", "demo")
    except ValueError as ve:
        print("Demo ValueError caught:", ve)

def demo_zero_division_error():
    try:
        x = 1 / 0
    except ZeroDivisionError as zde:
        print("Demo ZeroDivisionError caught:", zde)

def demo_index_error():
    try:
        a = []
        _ = a[0]
    except IndexError as ie:
        print("Demo IndexError caught:", ie)

def demo_name_error():
    try:
        print(undefined_variable)  # NameError
    except NameError as ne:
        print("Demo NameError caught:", ne)

def demo_type_error():
    try:
        _ = "5" + 5
    except TypeError as te:
        print("Demo TypeError caught:", te)

def demo_overflow_error():
    try:
        # math.exp of a very large number can raise OverflowError in some Python builds
        _ = math.exp(10000)
    except OverflowError as oe:
        print("Demo OverflowError caught:", oe)
    except Exception as e:
        print("Demo Overflow example triggered different exception or produced inf:", e)

def demo_io_error():
    try:
        # Try opening a directory as a file to provoke an IOError on some systems (best-effort)
        with open("/", "r", encoding="utf-8") as f:
            pass
    except Exception as e:
        print("Demo IOError/File-related exception caught:", type(e).__name__, e)

def demo_import_error():
    try:
        import non_existent_module  # ImportError
    except ImportError as ie:
        print("Demo ImportError caught:", ie)

def demo_eof_error():
    try:
        # Simulate input() raising EOFError by manually raising it
        raise EOFError("Simulated EOF for demo.")
    except EOFError as ee:
        print("Demo EOFError caught:", ee)

def demo_syntax_error():
    compile_check("def f(:\n  pass")  # invalid python code to trigger SyntaxError

def run_all_demos():
    print("\n--- Running exception demos (for verification) ---")
    demo_syntax_error()
    demo_value_error()
    demo_zero_division_error()
    demo_index_error()
    demo_name_error()
    demo_type_error()
    demo_overflow_error()
    demo_io_error()
    demo_import_error()
    demo_eof_error()
    print("--- Exception demos complete ---\n")

# ---------------------------------------------------------------------
# Menu display & main loop (matches requested exact text & prompt)
# ---------------------------------------------------------------------
def print_main_menu():
    print("\nLANGHAM HOTEL MANAGEMENT SYSTEM")
    print("MENU")
    print("1. Add Rooms")
    print("2. Display Rooms")
    print("3. Allocate Rooms")
    print("4. De-Allocate Rooms")
    print("5. Display Room Allocation Details")
    print("6. Billing")
    print("7. Save the Room Allocations To a File")
    print("8. Show the Room Allocations From a File")
    print("9. Exit")
    # Note: hidden demo option below (press D) for testing exception handlers

def main():
    # ImportError demonstration handling for optional modules (not strictly needed)
    try:
        import json  # should exist; if not, caught below
    except ImportError:
        print("Notice: json module not available (ImportError caught). Continuing without it.")

    print("Welcome to LANGHAM HOTEL MANAGEMENT SYSTEM (Console Version)\n")
    while True:
        try:
            print_main_menu()
            choice = safe_input("Enter Your Choice Number Here: ").strip().upper()
            if choice == "":
                print("No choice entered. Please enter a number between 1 and 9.")
                continue
            if choice == "1":
                add_rooms()
            elif choice == "2":
                display_rooms()
            elif choice == "3":
                allocate_rooms()
            elif choice == "4":
                deallocate_rooms()
            elif choice == "5":
                display_room_allocation_details()
            elif choice == "6":
                billing()
            elif choice == "7":
                save_room_allocations_to_file()
            elif choice == "8":
                show_room_allocations_from_file()
            elif choice == "9":
                print("Exiting LANGHAM HOTEL MANAGEMENT SYSTEM. Goodbye!")
                break
            elif choice == "D":  # hidden demo option for instructor / testing
                run_all_demos()
            else:
                print("Invalid choice. Please enter a number from 1 to 9.")
        except EOFError:
            print("\nInput terminated unexpectedly (EOF). Exiting application.")
            break
        except KeyboardInterrupt:
            print("\nKeyboardInterrupt detected. Exiting application.")
            break
        except Exception as e:
            # Generic fallback - prints traceback for debugging but keeps app alive
            print("An unexpected error occurred in the main loop:", e)
            traceback.print_exc()

if __name__ == "__main__":
    main()
