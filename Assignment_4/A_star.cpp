#include <iostream>
#include <vector>
#include <string>
#include <unordered_map>
#include <queue>
#include <algorithm>
#include <set>

using namespace std;

struct Edge {
    string to;
    int cost;
};

unordered_map<string, int> h = {
    {"S", 10}, {"A", 7}, {"B", 6}, {"C", 5},
    {"D", 4},  {"E", 2}, {"F", 1}, {"G", 0}
};

unordered_map<string, vector<Edge>> graph = {
    {"S", {{"A", 2}, {"B", 5}}},
    {"A", {{"C", 2}, {"D", 6}}},
    {"B", {{"D", 1}, {"E", 4}}},
    {"C", {{"F", 3}, {"G", 12}}},
    {"D", {{"F", 2}, {"G", 7}}},
    {"E", {{"D", 2}, {"G", 3}}},
    {"F", {{"G", 2}}},
    {"G", {}}
};

struct Node {
    string name;
    int g;
    int f;

    bool operator>(const Node& other) const {
        return f > other.f;
    }
};

void aStarSearch(string start, string goal) {
    priority_queue<Node, vector<Node>, greater<Node>> open;
    unordered_map<string, int> g_score;
    unordered_map<string, string> parent;
    set<string> closed;

    g_score[start] = 0;
    open.push({start, 0, h[start]});
    parent[start] = "";

    cout << "=== A* SEARCH EXECUTION ===" << endl;
    int step = 0;

    while (!open.empty()) {
        Node current = open.top();
        open.pop();

        if (closed.count(current.name)) continue;

        closed.insert(current.name);

        cout << "\nStep " << step++ << ": Expanding Node '" << current.name 
             << "' [g=" << current.g << ", h=" << h[current.name] 
             << ", f=" << current.f << "]" << endl;

        if (current.name == goal) {
            cout << "\nGoal state '" << goal << "' selected for expansion!" << endl;
            break;
        }

        for (const auto& edge : graph[current.name]) {
            string neighbor = edge.to;
            int new_g = current.g + edge.cost;

            if (!g_score.count(neighbor) || new_g < g_score[neighbor]) {
                g_score[neighbor] = new_g;
                parent[neighbor] = current.name;
                int new_f = new_g + h[neighbor];
                open.push({neighbor, new_g, new_f});
            }
        }
    }

    vector<string> path;
    string curr = goal;
    while (curr != "") {
        path.push_back(curr);
        curr = parent[curr];
    }
    reverse(path.begin(), path.end());

    cout << "\nFinal Optimal Path: ";
    for (size_t i = 0; i < path.size(); ++i) {
        cout << path[i] << (i + 1 < path.size() ? " -> " : "");
    }
    cout << "\nTotal Path Cost: " << g_score[goal] << endl;
}

int main() {
    aStarSearch("S", "G");
    return 0;
}