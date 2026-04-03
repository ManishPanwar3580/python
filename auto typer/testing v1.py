import pyautogui
import time
import random

text = """#include <iostream>
using namespace std;

class ParkingLot {
private:
    int totalSlots;
    int availableSlots;
    int parkedVehicles;
    double ratePerHour;
    double totalRevenue;

public:
    void initialize(int slots, double rate) {
        totalSlots = slots;
        availableSlots = slots;
        parkedVehicles = 0;
        ratePerHour = rate;
        totalRevenue = 0.0;
    }

    bool parkVehicle() {
        if (availableSlots > 0) {
            availableSlots--;
            parkedVehicles++;
            return true;
        }
        return false;
    }

    bool removeVehicle(int hours) {
        if (parkedVehicles > 0) {
            double bill = hours * ratePerHour;
            totalRevenue += bill;
            parkedVehicles--;
            availableSlots++;

            // Manual 2 decimal formatting
            long long temp = bill * 100;
            cout << "Bill: " << temp / 100 << ".";

            int decimal = temp % 100;
            if (decimal < 10) cout << "0";
            cout << decimal << endl;

            return true;
        }
        return false;
    }

    void displayStatus() {
        cout << "Total Slots: " << totalSlots << endl;
        cout << "Available Slots: " << availableSlots << endl;
        cout << "Parked Vehicles: " << parkedVehicles << endl;

        // Manual 2 decimal formatting for revenue
        long long temp = totalRevenue * 100;
        cout << "Total Revenue: " << temp / 100 << ".";

        int decimal = temp % 100;
        if (decimal < 10) cout << "0";
        cout << decimal << endl;
    }
};

int main() {
    ParkingLot p;
    int slots, operations;
    double rate;

    cin >> slots >> rate;
    p.initialize(slots, rate);

    cin >> operations;

    for (int i = 0; i < operations; i++) {
        char op;
        cin >> op;

        if (op == 'P') {
            if (!p.parkVehicle()) {
                cout << "Parking Full" << endl;
            }
        }
        else if (op == 'R') {
            int hours;
            cin >> hours;
            if (!p.removeVehicle(hours)) {
                cout << "No Vehicles Parked" << endl;
            }
        }
        else if (op == 'S') {
            p.displayStatus();
        }
    }

    return 0;
}"""

# Wait so you can click where to type
print("Place your cursor where you want to type...")
time.sleep(5)

for char in text:
    pyautogui.write(char)
    
    # Random delay to simulate human typing
    time.sleep(random.uniform(0.03, 0.15))