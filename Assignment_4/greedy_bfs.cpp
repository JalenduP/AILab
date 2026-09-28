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
    string parent;
    int h_val;

    bool operator>(const Node& other) const {
        return h_val > other.h_val;
    }
};

void greedyBestFirstSearch(string start, string goal) {
    priority_queue<Node, vector<Node>, greater<Node>> open;
    unordered_map<string, string> parent;
    set<string> closed;

    open.push({start, "", h[start]});
    int step = 0;

    cout << "=== GREEDY BEST-FIRST SEARCH EXECUTION ===" << endl;

    while (!open.empty()) {
        Node current = open.top();
        open.pop();

        if (closed.count(current.name)) continue;

        closed.insert(current.name);
        parent[current.name] = current.parent;

        cout << "\nStep " << step++ << ": Expanded Node '" << current.name 
             << "' (h = " << current.h_val << ")" << endl;

        if (current.name == goal) {
            cout << "\nGoal state '" << goal << "' reached!" << endl;
            break;
        }

        for (const auto& edge : graph[current.name]) {
            if (!closed.count(edge.to)) {
                open.push({edge.to, current.name, h[edge.to]});
            }
        }
    }

    vector<string> path;
    string curr = goal;
    int total_cost = 0;

    while (curr != "") {
        path.push_back(curr);
        string p = parent[curr];
        if (p != "") {
            for (const auto& edge : graph[p]) {
                if (edge.to == curr) {
                    total_cost += edge.cost;
                    break;
                }
            }
        }
        curr = p;
    }
    reverse(path.begin(), path.end());

    cout << "\nFinal Path: ";
    for (size_t i = 0; i < path.size(); ++i) {
        cout << path[i] << (i + 1 < path.size() ? " -> " : "");
    }
    cout << "\nTotal Path Cost: " << total_cost << endl;
}

int main() {
    greedyBestFirstSearch("S", "G");
    return 0;
}