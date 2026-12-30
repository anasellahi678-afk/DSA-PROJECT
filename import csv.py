#include <iostream>
#include <vector>
#include <queue>
#include <string>
#include <iomanip>
#include <limits>
#include <functional>
#include <algorithm>
using namespace std;

const int V = 26;
const double INF = 1e9;

// Location names
string places[V] = {
    "Home - House No. 685, A Block",
    "Mian Muhammad Hassan Park",
    "Nadeem Park",
    "Moon Market Park",
    "Ya Rasool Allah Park",
    "Tauheed Park",
    "Ishaq Haroon Hospital",
    "Lahore Psychiatric Hospital",
    "Dr Khalil's Clinic",
    "Hussain Memorial Hospital",
    "Haq Hospital",
    "WASA Training Center",
    "Govt. Degree College for Women",
    "Lal School",
    "Pakistan Post Model Girls High School",
    "Pak Public Foundation School",
    "Muqadas Mosque",
    "Hayat-un-Nabi Mosque",
    "Gulzar-e-Madina Mosque",
    "Ya Rasool Allah Mosque",
    "Jamia Masjid Barkhurdaran",
    "Imtiaz Mega Gulshan-e-Ravi",
    "Malik Rice Traders",
    "Jinnah Memorial College",
    "Cambridge Girls College",
    "MAO College"
};

// Adjacency list
vector<pair<int, double>> adj[V];

// Store distances from home
double homeDistance[V] = {
    0, 0.26, 0.51, 0.56, 0.60, 0.64,
    1.53, 1.83, 1.84, 1.96, 2.09,
    0.50, 0.68, 1.16, 1.29, 1.43,
    0.21, 0.31, 0.53, 0.54, 0.66,
    0.68, 1.26, 2.04, 2.79, 2.68
};

// Function to display heading
void heading() {
    cout << "\n==========================================\n";
    cout << "       SHORTEST WALKING PATH PROJECT\n";
    cout << "          USING GRAPH ALGORITHM\n";
    cout << "==========================================\n";
}

// Add an undirected edge
void addEdge(int u, int v, double weight) {
    adj[u].push_back({v, weight});
    adj[v].push_back({u, weight});
}

// Build complete graph
void buildGraph() {

    // Connect home with all locations
    for (int i = 1; i < V; i++) {
        addEdge(0, i, homeDistance[i]);
    }

    // Sample estimated connections between nearby places
    addEdge(1, 2, 0.30);
    addEdge(2, 3, 0.35);
    addEdge(3, 4, 0.25);
    addEdge(4, 5, 0.32);

    addEdge(6, 7, 0.55);
    addEdge(7, 8, 0.40);
    addEdge(8, 9, 0.45);
    addEdge(9, 10, 0.50);

    addEdge(11, 12, 0.35);
    addEdge(12, 13, 0.45);
    addEdge(13, 14, 0.40);
    addEdge(14, 15, 0.50);

    addEdge(16, 17, 0.20);
    addEdge(17, 18, 0.30);
    addEdge(18, 19, 0.25);
    addEdge(19, 20, 0.35);

    addEdge(21, 22, 0.65);
    addEdge(22, 23, 0.80);
    addEdge(23, 24, 0.75);
    addEdge(24, 25, 0.60);
}

// Display all locations
void displayPlaces() {
    heading();
    cout << "\nAVAILABLE LOCATIONS\n";
    cout << "------------------------------------------\n";

    for (int i = 0; i < V; i++) {
        cout << setw(2) << i << " : " << places[i] << endl;
    }

    cout << "------------------------------------------\n";
}

// Display only destination places
void displayDestinations() {
    cout << "\nDESTINATIONS FROM HOME\n";

    for (int i = 1; i < V; i++) {
        cout << i << ". " << places[i] << endl;
    }
}

// Display graph using adjacency list
void displayGraph() {
    heading();
    cout << "\nGRAPH ADJACENCY LIST\n";
    cout << "------------------------------------------\n";

    for (int i = 0; i < V; i++) {
        cout << "\n" << i << " (" << places[i] << ")\n";
        cout << "Connected to: ";

        for (auto edge : adj[i]) {
            cout << edge.first << " ["
                 << fixed << setprecision(2)
                 << edge.second << " km]  ";
        }

        cout << endl;
    }

    cout << "\n------------------------------------------\n";
}

// Display all home distances
void displayDistances() {
    heading();
    cout << "\nDISTANCE TABLE FROM HOME\n";
    cout << "------------------------------------------\n";

    cout << left << setw(8) << "ID"
         << setw(38) << "PLACE"
         << "DISTANCE\n";

    cout << "------------------------------------------\n";

    for (int i = 1; i < V; i++) {
        cout << left << setw(8) << i
             << setw(38) << places[i]
             << fixed << setprecision(2)
             << homeDistance[i] << " km\n";
    }

    cout << "------------------------------------------\n";
}

// Count total edges
int countEdges() {
    int total = 0;

    for (int i = 0; i < V; i++) {
        total += adj[i].size();
    }

    return total / 2;
}

// Display graph information
void graphInformation() {
    heading();

    cout << "\nGRAPH INFORMATION\n";
    cout << "------------------------------------------\n";
    cout << "Total vertices       : " << V << endl;
    cout << "Total destinations   : " << V - 1 << endl;
    cout << "Total edges          : " << countEdges() << endl;
    cout << "Graph type           : Undirected\n";
    cout << "Graph weight         : Distance in KM\n";
    cout << "Representation       : Adjacency List\n";
    cout << "Algorithm            : Dijkstra\n";
    cout << "Travel mode          : Walking\n";
    cout << "------------------------------------------\n";
}

// Check valid location ID
bool validLocation(int id) {
    return id >= 0 && id < V;
}

// Display path
void printPath(const vector<int>& path) {

    cout << "\nSHORTEST ROUTE:\n";

    for (int i = 0; i < (int)path.size(); i++) {
        cout << places[path[i]];

        if (i != (int)path.size() - 1) {
            cout << "\n       |\n";
            cout << "       v\n";
        }
    }

    cout << endl;
}

// Dijkstra shortest path
void dijkstra(int source, int destination) {

    vector<double> dist(V, INF);
    vector<int> parent(V, -1);

    priority_queue<
        pair<double, int>,
        vector<pair<double, int>>,
        greater<pair<double, int>>
    > pq;

    dist[source] = 0;
    pq.push({0, source});

    // Process vertices
    while (!pq.empty()) {

        double currentDistance = pq.top().first;
        int u = pq.top().second;
        pq.pop();

        if (currentDistance > dist[u]) {
            continue;
        }

        // Explore neighboring vertices
        for (auto edge : adj[u]) {

            int v = edge.first;
            double weight = edge.second;

            double newDistance = dist[u] + weight;

            if (newDistance < dist[v]) {

                dist[v] = newDistance;
                parent[v] = u;

                pq.push({dist[v], v});
            }
        }
    }

    // Check destination
    if (dist[destination] == INF) {
        cout << "\nNo route available!\n";
        return;
    }

    // Reconstruct path
    vector<int> path;

    int current = destination;

    while (current != -1) {
        path.push_back(current);
        current = parent[current];
    }

    reverse(path.begin(), path.end());

    // Display results
    heading();

    cout << "\nDIJKSTRA SHORTEST PATH RESULT\n";
    cout << "------------------------------------------\n";

    cout << "Source ID      : " << source << endl;
    cout << "Source         : " << places[source] << endl;

    cout << "\nDestination ID : " << destination << endl;
    cout << "Destination    : " << places[destination] << endl;

    printPath(path);

    cout << "\nTotal Distance : "
         << fixed << setprecision(2)
         << dist[destination] << " km\n";

    cout << "Total Stops    : " << path.size() - 1 << endl;

    cout << "------------------------------------------\n";
}

// Find shortest path from home
void findFromHome() {

    displayDestinations();

    int destination;

    cout << "\nEnter destination ID: ";
    cin >> destination;

    if (!validLocation(destination)) {
        cout << "\nInvalid destination ID!\n";
        return;
    }

    dijkstra(0, destination);
}

// Find path between any two locations
void findBetweenPlaces() {

    displayPlaces();

    int source, destination;

    cout << "\nEnter source ID: ";
    cin >> source;

    cout << "Enter destination ID: ";
    cin >> destination;

    if (!validLocation(source) || !validLocation(destination)) {
        cout << "\nInvalid location ID!\n";
        return;
    }

    if (source == destination) {
        cout << "\nBoth locations are the same.\n";
        cout << "Distance = 0.00 km\n";
        return;
    }

    dijkstra(source, destination);
}

// Show direct distance from home
void showDirectDistance() {

    displayDestinations();

    int id;

    cout << "\nEnter destination ID: ";
    cin >> id;

    if (!validLocation(id)) {
        cout << "\nInvalid location ID!\n";
        return;
    }

    if (id == 0) {
        cout << "\nYou are already at Home.\n";
        return;
    }

    cout << "\nPlace: " << places[id] << endl;

    cout << "Direct Home Edge Distance: "
         << fixed << setprecision(2)
         << homeDistance[id] << " km\n";
}

// Search a place by name
void searchPlace() {

    cin.ignore(numeric_limits<streamsize>::max(), '\n');

    string searchName;

    cout << "\nEnter place name to search: ";
    getline(cin, searchName);

    bool found = false;

    for (int i = 0; i < V; i++) {

        if (places[i].find(searchName) != string::npos) {

            cout << "\nPlace Found!\n";
            cout << "ID   : " << i << endl;
            cout << "Name : " << places[i] << endl;

            if (i != 0) {
                cout << "Estimated home distance: "
                     << homeDistance[i] << " km\n";
            }

            found = true;
        }
    }

    if (!found) {
        cout << "\nPlace not found!\n";
    }
}

// Display menu
void displayMenu() {

    cout << "\n\n============== MAIN MENU ==============\n";

    cout << "1. Display All Locations\n";
    cout << "2. Display Distance Table\n";
    cout << "3. Display Graph\n";
    cout << "4. Graph Information\n";
    cout << "5. Find Shortest Path From Home\n";
    cout << "6. Find Path Between Any Two Places\n";
    cout << "7. Show Direct Home Distance\n";
    cout << "8. Search a Location\n";
    cout << "9. Exit\n";

    cout << "=======================================\n";
    cout << "Enter your choice: ";
}

// Main function
int main() {

    buildGraph();

    int choice;

    do {

        heading();
        displayMenu();

        if (!(cin >> choice)) {
            cin.clear();
            cin.ignore(numeric_limits<streamsize>::max(), '\n');
            cout << "\nPlease enter a valid number!\n";
            continue;
        }

        switch (choice) {

        case 1:
            displayPlaces();
            break;

        case 2:
            displayDistances();
            break;

        case 3:
            displayGraph();
            break;

        case 4:
            graphInformation();
            break;

        case 5:
            findFromHome();
            break;

        case 6:
            findBetweenPlaces();
            break;

        case 7:
            showDirectDistance();
            break;

        case 8:
            searchPlace();
            break;

        case 9:
            cout << "\nThank you for using the program!\n";
            cout << "Program closed successfully.\n";
            break;

        default:
            cout << "\nInvalid choice! Please try again.\n";
        }

    } while (choice != 9);

    return 0;
}