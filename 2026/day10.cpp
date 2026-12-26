#include "iostream"
#include "fstream"
#include "string.h"
#include "vector"
#include "map"
#include "queue"
#include "set"
using namespace std;

class BSPriorityQueue
{
public:
    vector<vector<pair<int, int>>> elements;
    vector<int> weights;

    void add(vector<pair<int, int>> const &element, int const weight)
    {
        elements.push_back(element);
        weights.push_back(weight);

        if (elements.size() == 1)
            return;
        for (int i = elements.size() - 2; i >= 0; i--)
        {
            if (weight < weights[i])
            {
                break;
            }
            swap(i, i + 1);
        }
    }

    int getIndex(vector<pair<int, int>> const &element)
    {
        for (int i = 0; i < elements.size(); i++)
        {
            if (elements[i] == element)
            {
                return i;
            }
        }
        return -1;
    }

    void swap(int const first, int const second)
    {
        if (first >= elements.size() || second >= elements.size() || first < 0 || second < 0)
            throw out_of_range("Tried swapping out of range");
        vector<pair<int, int>> temp = elements[first];
        int temp2 = weights[first];

        elements[first] = elements[second];
        weights[first] = weights[second];

        elements[second] = temp;
        weights[second] = temp2;
    }

    void changePriority(int const index, int const newWeight)
    {
        if (index >= elements.size())
            throw out_of_range("Tried changing priority of index out of bounds.");
        if (elements.size() == 0)
            return;
        if (elements.size() == 1)
        {
            weights[index] = newWeight;
            return;
        }
        if (newWeight < weights[index])
        {
            // move towards back
            for (int i = index + 1; i < elements.size(); i++)
            {
                if (newWeight >= weights[i])
                {
                    break;
                }
                swap(i - 1, i);
            }
        }
        else if (newWeight > weights[index])
        {
            // move towards front
            for (int i = index - 1; i >= 0; i--)
            {
                if (newWeight < weights[i])
                {
                    break;
                }
                swap(i, i + 1);
            }
        }
    }

    vector<pair<int, int>> pop()
    {
        if (elements.empty())
            throw out_of_range("Tried popping on empty queue.");
        vector<pair<int, int>> top = elements.back();
        elements.pop_back();
        weights.pop_back();
        return top;
    }
};

class ComparePriorities
{
public:
    bool operator()(const pair<int, vector<pair<int, int>>> l, const pair<int, vector<pair<int, int>>> r)
    {
        return l.first > r.first;
    }
};

class Region
{
public:
    vector<vector<bool>> rows;
    vector<pair<int, int>> robots;
    vector<pair<int, int>> goals;

    Region()
    {
    }

    void addRow(vector<bool> const &row)
    {
        if (row.empty())
            throw invalid_argument("Empty row");
        rows.push_back(row);
    }

    int width()
    {
        if (rows.empty())
            return 0;
        return rows[0].size();
    }

    int height()
    {
        if (rows.empty())
            return 0;
        return rows.size();
    }

    void print()
    {
        for (int y = 0; y < height(); y++)
        {
            for (int x = 0; x < width(); x++)
            {
                cout << (rows[y][x] ? '#' : '.');
            }
            cout << '\n';
        }
    }

    void printWithPositions(vector<pair<int, int>> positions)
    {
        for (int y = 0; y < height(); y++)
        {
            for (int x = 0; x < width(); x++)
            {
                bool drew = false;
                for (pair<int, int> pos : positions)
                {
                    if (x == pos.first && y == pos.second)
                    {
                        cout << 'X';
                        drew = true;
                        break;
                    }
                }
                if (drew)
                    continue;
                cout << (rows[y][x] ? '#' : '.');
            }
            cout << '\n';
        }
    }

    void addRobot(int const x, int const y)
    {
        robots.push_back(pair(x, y));
    }

    void addGoal(int const x, int const y)
    {
        goals.push_back(pair(x, y));
    }

    vector<pair<int, int>> getRobots()
    {
        return robots;
    }

    map<pair<int, int>, pair<int, int>> getRobotGoalMatches()
    {
        map<pair<int, int>, pair<int, int>> matches;

        for (pair<int, int> const &robot : robots)
        {
            matches[robot] = bfsClosestGoal(robot);
        }
        return matches;
    }

    void sortGoals()
    {
        map<pair<int, int>, pair<int, int>> mappings = getRobotGoalMatches();
        robots.clear();
        goals.clear();
        for (auto &&i : mappings)
        {
            robots.push_back(i.first);
            goals.push_back(i.second);
        }
    }

    pair<int, int> bfsClosestGoal(pair<int, int> const &start)
    {
        queue<pair<int, int>> queued_coords;
        queued_coords.push(start);

        set<pair<int, int>> visited;

        while (!queued_coords.empty())
        {
            pair<int, int> current = queued_coords.front();
            queued_coords.pop();

            if (visited.count(current) == 1)
                continue;
            visited.insert(current);

            for (pair<int, int> goal : goals)
            {
                if (current == goal)
                    return goal;
            }

            for (pair<int, int> direction : {pair(1, 0), pair(0, -1), pair(-1, 0), pair(0, 1)})
            {
                pair<int, int> next_location = pair(current.first + direction.first, current.second + direction.second);
                if (rows[next_location.second][next_location.first])
                    continue;
                if (visited.count(next_location) == 1)
                    continue;
                queued_coords.push(next_location);
            }
        }
        return pair(-1, -1);
    }

    int heuristic(vector<pair<int, int>> positions)
    {
        int max_dist = 0;
        for (int i = 0; i < positions.size(); i++)
        {
            int dist = abs(goals[i].first - positions[i].first) + abs(goals[i].second - positions[i].second);
            max_dist = max(dist, max_dist);
        }
        return max_dist;
    }

    int getShortestBFSPath()
    {
        sortGoals();
        queue<pair<int, vector<pair<int, int>>>> queued_nodes;
        queued_nodes.push(pair(0, robots));

        map<vector<pair<int, int>>, vector<pair<int, int>>> predecessors;

        set<vector<pair<int, int>>> visited_positions;

        while (!queued_nodes.empty())
        {
            vector<pair<int, int>> current = queued_nodes.front().second;
            int currentCost = queued_nodes.front().first;
            queued_nodes.pop();

            if (visited_positions.count(current) > 0)
                continue;
            visited_positions.insert(current);

            if (current == goals)
            {
                return currentCost;
            }

            for (pair<int, int> direction : {pair(1, 0), pair(0, -1), pair(-1, 0), pair(0, 1)})
            {
                vector<pair<int, int>> new_positions;
                bool made_change = false;
                for (pair<int, int> position : current)
                {
                    pair<int, int> next_location = pair(position.first + direction.first, position.second + direction.second);
                    if (!rows[next_location.second][next_location.first])
                    {
                        made_change = true;
                        new_positions.push_back(next_location);
                        continue;
                    }
                    new_positions.push_back(position);
                }
                if (made_change && visited_positions.count(new_positions) == 0)
                {
                    predecessors[new_positions] = current;
                    queued_nodes.push(pair(currentCost + 1, new_positions));
                }
            }
        }
        return -1;
    }

    int getShortestSimultaneousPath()
    {
        sortGoals();
        priority_queue<pair<int, vector<pair<int, int>>>, vector<pair<int, vector<pair<int, int>>>>, ComparePriorities> queued_nodes;
        queued_nodes.push(pair(0, robots));

        set<vector<pair<int, int>>> visited_positions;
        map<vector<pair<int, int>>, int> costs;
        costs[robots] = 0;

        while (!queued_nodes.empty())
        {
            vector<pair<int, int>> current = queued_nodes.top().second;
            queued_nodes.pop();

            if (visited_positions.count(current) > 0)
                continue;
            visited_positions.insert(current);

            if (current == goals)
            {
                return costs[current];
            }

            for (pair<int, int> direction : {pair(1, 0), pair(0, -1), pair(-1, 0), pair(0, 1)})
            {
                vector<pair<int, int>> new_positions;
                bool made_change = false;
                for (pair<int, int> position : current)
                {
                    pair<int, int> next_location = pair(position.first + direction.first, position.second + direction.second);
                    if (!rows[next_location.second][next_location.first])
                    {
                        made_change = true;
                        new_positions.push_back(next_location);
                        continue;
                    }
                    new_positions.push_back(position);
                }
                if (made_change && visited_positions.count(new_positions) == 0)
                {
                    if (costs.count(new_positions) == 0 || costs[new_positions] > costs[current] + 1) {
                        costs[new_positions] = costs[current] + 1;
                        queued_nodes.push(pair(costs[new_positions] + heuristic(new_positions), new_positions));
                    }
                }
            }
        }

        return -1;
    }
};

int main()
{
    string line;
    ifstream file("day10.txt");

    vector<Region> regions;

    Region currentRegion;
    while (getline(file, line))
    {
        if (line.empty())
        {
            regions.push_back(currentRegion);
            currentRegion = Region();
            continue;
        }
        vector<bool> row(line.size(), false);
        for (int x = 0; x < line.size(); x++)
        {
            if (line[x] == '@')
            {
                currentRegion.addRobot(x, currentRegion.height());
                continue;
            }
            else if (line[x] == 'S')
            {
                currentRegion.addGoal(x, currentRegion.height());
                continue;
            }
            row[x] = (line[x] == '#');
        }
        currentRegion.addRow(row);
    }
    regions.push_back(currentRegion);
    for (Region region : regions)
    {
        cout << region.getShortestSimultaneousPath() << '\n';
    }

    return 0;
}