#include "iostream"
#include "string"
#include "fstream"
#include "vector"
#include "map"
#include "queue"
#include "set"
#include "bitset"
#include "cmath"
using namespace std;

class ComparePriorities
{
public:
    bool operator()(const pair<long long, pair<long long, pair<long long, long long>>> l, const pair<long long, pair<long long, pair<long long, long long>>> r)
    {
        return l.first > r.first;
    }
};

enum DIRECTION
{
    RIGHT,
    UP,
    LEFT,
    DOWN
};

class Paths
{
public:
    map<DIRECTION, bool> connectivity;
    map<set<DIRECTION>, long long> paths;

    Paths()
    {
    }

    Paths(map<set<DIRECTION>, long long> const &costs)
    {
        connectivity[LEFT] = false;
        connectivity[RIGHT] = false;
        connectivity[UP] = false;
        connectivity[DOWN] = false;

        paths = costs;
        for (pair<set<DIRECTION>, long long> path : paths)
        {
            if (path.first.count(LEFT) == 1) {
                connectivity[LEFT] = true;
            }

            if (path.first.count(RIGHT) == 1) {
                connectivity[RIGHT] = true;
            }
            if (path.first.count(UP) == 1) {
                connectivity[UP] = true;
            }
            if (path.first.count(DOWN) == 1) {
                connectivity[DOWN] = true;
            }
        }
    }
};

long long getDijkstraCost(vector<vector<char>> const &room, map<char, Paths> &paths, DIRECTION startDir, DIRECTION endDir, pair<long long,long long> const& start, pair<long long,long long> const& end)
{
    priority_queue<pair<long long, pair<long long, pair<long long, long long>>>, vector<pair<long long, pair<long long, pair<long long, long long>>>>, ComparePriorities> queuedPositions;
    queuedPositions.push(pair(0, pair(startDir, start)));

    set<pair<long long, pair<long long, long long>>> visitedPositions;

    map<pair<long long,pair<long long, long long>>, long long> costs;
    costs[queuedPositions.top().second] = 0;

    long long best = -1;

    while (!queuedPositions.empty())
    {
        pair<long long, pair<long long, long long>> current = queuedPositions.top().second;
        queuedPositions.pop();

        if (visitedPositions.count(current) == 1)
            continue;
        if (current.second.first < 0 || current.second.second < 0 || current.second.first >= room.size() || current.second.second >= room.size())
            continue;
        visitedPositions.insert(current);

        if (current.second == end)
        {
            for (pair<set<DIRECTION>, long long> path : paths.at(room[current.second.second][current.second.first]).paths)
            {
                if (path.first.count(DIRECTION(current.first)) == 1 && path.first.count(endDir))
                {
                    long long totalCost = costs[current] + path.second;
                    if (best == -1 || totalCost < best) best = totalCost;
                }
            }
        }

        for (pair<set<DIRECTION>, long long> path : paths[room[current.second.second][current.second.first]].paths)
        {
            map<DIRECTION, bool> conn = paths[room[current.second.second][current.second.first]].connectivity;
            DIRECTION curr = DIRECTION(current.first);
            if (path.first.count(curr) == 1)
            {
                if (curr != LEFT && path.first.count(LEFT) == 1)
                {
                    pair<long long, pair<long long, long long>> nextPosition = pair(RIGHT, pair(current.second.first - 1, current.second.second));
                    if (costs.count(nextPosition) == 0 || costs[current] + 1 + path.second < costs[nextPosition])
                    {
                        costs[nextPosition] = costs[current] + 1 + path.second;
                        queuedPositions.push(pair(costs[nextPosition], nextPosition));
                    }
                    continue;
                }
                if (curr != RIGHT && path.first.count(RIGHT) == 1)
                {
                    pair<long long, pair<long long, long long>> nextPosition = pair(LEFT, pair(current.second.first + 1, current.second.second));
                    if (current.second.first < room.size() && (costs.count(nextPosition) == 0 || costs[current] + 1 + path.second < costs[nextPosition]))
                    {
                        costs[nextPosition] = costs[current] + 1 + path.second;
                        queuedPositions.push(pair(costs[nextPosition], nextPosition));
                    }
                    continue;
                }
                if (curr != UP && path.first.count(UP) == 1)
                {
                    pair<long long, pair<long long, long long>> nextPosition = pair(DOWN, pair(current.second.first, current.second.second - 1));
                    if (current.second.second >= 0 && (costs.count(nextPosition) == 0 || costs[current] + 1 + path.second < costs[nextPosition]))
                    {
                        costs[nextPosition] = costs[current] + 1 + path.second;
                        queuedPositions.push(pair(costs[nextPosition], nextPosition));
                    }
                    continue;
                }
                if (curr != DOWN && path.first.count(DOWN) == 1)
                {
                    pair<long long,pair<long long, long long>> nextPosition = pair(UP, pair(current.second.first, current.second.second + 1));
                    if (current.second.second < room.size() && (costs.count(nextPosition) == 0 || costs[current] + 1 + path.second < costs[nextPosition]))
                    {
                        costs[nextPosition] = costs[current] + 1 + path.second;
                        queuedPositions.push(pair(costs[nextPosition], nextPosition));
                    }
                    continue;
                }
            }
        }
    }
    return best;
}

long long getBFSPath(vector<vector<bool>> const &room, pair<long long, long long> const &start, pair<long long, long long> const &end)
{
    if (room[start.second][start.first]) return -1;

    queue<pair<long long, long long>> queuedPositions;
    queuedPositions.push(start);

    set<pair<long long, long long>> visitedPositions;
    map<pair<long long, long long>, pair<long long, long long>> previousPositions;

    while (!queuedPositions.empty())
    {
        pair<long long, long long> current = queuedPositions.front();
        queuedPositions.pop();
        visitedPositions.insert(current);

        if (current == end)
        {
            long long totalSteps = 0;
            while (previousPositions.count(current) == 1)
            {
                totalSteps++;
                current = previousPositions[current];
            }
            return totalSteps;
        }

        for (pair<long long, long long> direction : {pair(1, 0), pair(0, -1), pair(-1, 0), pair(0, 1)})
        {
            pair<long long, long long> nextPosition = pair(current.first + direction.first, current.second + direction.second);
            if (nextPosition.first < 0 || nextPosition.second < 0 || nextPosition.first >= room.size() || nextPosition.second >= room[0].size())
                continue;
            if (room[nextPosition.second][nextPosition.first])
                continue;
            if (visitedPositions.count(nextPosition) > 0)
                continue;
            queuedPositions.push(nextPosition);
            previousPositions[nextPosition] = current;
        }
    }
    return -1;
}

Paths getPathsReal(vector<vector<bool>> const &realRoom)
{
    // returns a map of long longegers: the key long longeger is the direction, from binary (0000) to decimal
    // reference table:
    // x000 is right, 0x00 is up, 00x0 is left, 000x is down.
    // long longeger value is the length of the shortest path between the two edges. -1 means there is no path.

    // works by: we assume entrances is on the middle of every edge.
    // between these two polong longs, do a bfs search for the shortest path.

    map<set<DIRECTION>, long long> shortestPaths;
    long long heightCenter = long(realRoom.size() / 2);
    long long widthCenter = long(realRoom.size() / 2);
    // 3 = 0011: left-down
    shortestPaths[{LEFT, DOWN}] = getBFSPath(realRoom, pair(0, heightCenter), pair(widthCenter, realRoom.size() - 1));
    // 6 = 0110: up-left  | 5 = 0101: up-down
    shortestPaths[{UP, DOWN}] = getBFSPath(realRoom, pair(widthCenter, 0), pair(widthCenter, realRoom.size() - 1));
    shortestPaths[{UP, LEFT}] = getBFSPath(realRoom, pair(widthCenter, 0), pair(0, heightCenter));
    // 12 = 1100: right-up | 10 = 1010: right-left | 9 = 1001: right-down
    shortestPaths[{RIGHT, DOWN}] = getBFSPath(realRoom, pair(realRoom.size() - 1, heightCenter), pair(widthCenter, realRoom.size() - 1));
    shortestPaths[{RIGHT, LEFT}] = getBFSPath(realRoom, pair(0, heightCenter), pair(realRoom[0].size() - 1, heightCenter));
    shortestPaths[{RIGHT, UP}] = getBFSPath(realRoom, pair(realRoom.size() - 1, heightCenter), pair(widthCenter, 0));

    map<set<DIRECTION>, long long>::iterator it;
    for (it = shortestPaths.begin(); it != shortestPaths.end();)
    {
        if (it->second == -1)
        {
            shortestPaths.erase(it++);
        }
        else
        {
            it++;
        }
    }
    
    return Paths(shortestPaths);
}

Paths getPathsRecursive(vector<vector<char>> const& room, map<char, Paths> & realPaths) {
    map<set<DIRECTION>, long long> shortestPaths;

    long long DIAMETER = room.size();
    pair<long long,long long> upEnd = pair(long(DIAMETER / 2), 0);
    pair<long long,long long> downEnd = pair(long(DIAMETER / 2), DIAMETER - 1);
    pair<long long,long long> rightEnd = pair(DIAMETER - 1, long(DIAMETER / 2));
    pair<long long,long long> leftEnd = pair(0, long(DIAMETER / 2));

    // 3 = 0011: left-down
    shortestPaths[{LEFT, DOWN}] = getDijkstraCost(room, realPaths, LEFT, DOWN, leftEnd, downEnd);
    // 6 = 0110: up-left  | 5 = 0101: up-down
    shortestPaths[{UP, DOWN}] = getDijkstraCost(room, realPaths, UP, DOWN, upEnd, downEnd);
    shortestPaths[{UP, LEFT}] = getDijkstraCost(room, realPaths, UP, LEFT, upEnd, leftEnd);
    // 12 = 1100: right-up | 10 = 1010: right-left | 9 = 1001: right-down
    shortestPaths[{RIGHT, DOWN}] = getDijkstraCost(room, realPaths, RIGHT, DOWN, rightEnd, downEnd);
    shortestPaths[{RIGHT, LEFT}] = getDijkstraCost(room, realPaths, RIGHT, LEFT, rightEnd, leftEnd);
    shortestPaths[{RIGHT, UP}] = getDijkstraCost(room, realPaths, RIGHT, UP, rightEnd, upEnd);

    map<set<DIRECTION>, long long>::iterator it;
    for (it = shortestPaths.begin(); it != shortestPaths.end();)
    {
        if (it->second == -1)
        {
            shortestPaths.erase(it++);
        }
        else
        {
            it++;
        }
    }

    return Paths(shortestPaths);
}

int main()
{
    string line;
    ifstream file("day12.txt");

    map<char, vector<vector<char>>> recursiveRooms;
    map<char, vector<vector<bool>>> realRooms;

    char key;
    long long stage = 0;
    // 0 är hitta nyckel, 1 är läsa rekursivt rum, 2 är läsa verkligt rum
    vector<vector<char>> currentRecursive;
    vector<vector<bool>> currentReal;

    while (getline(file, line))
    {
        switch (stage)
        {
        case 0:
            if (line.empty())
            {
                continue;
            }
            else
            {
                bool foundKey = false;
                for (char c : line)
                {
                    if (foundKey)
                    {
                        key = c;
                        stage++;
                        break;
                    }
                    if (c == '"')
                    {
                        foundKey = true;
                    }
                }
                continue;
            }
        case 1:
            if (line.empty() && currentRecursive.size() != 0)
            {
                recursiveRooms[key] = currentRecursive;
                currentRecursive.clear();
                stage++;
            }
            else if (!line.empty())
            {
                vector<char> roomRow;
                for (char c : line)
                {
                    roomRow.push_back(c);
                }
                currentRecursive.push_back(roomRow);
            }
            continue;
        case 2:
            if (line.empty() && currentReal.size() != 0)
            {
                realRooms[key] = currentReal;
                currentReal.clear();
                stage = 0;
            }
            else if (!line.empty())
            {
                vector<bool> roomRow;
                for (char c : line)
                {
                    roomRow.push_back(c == '#');
                }
                currentReal.push_back(roomRow);
            }
            continue;
        }
    }
    realRooms[key] = currentReal;

    map<char, Paths> pathsReal;
    for (pair<char, vector<vector<bool>>> room : realRooms)
    {
        pathsReal[room.first] = getPathsReal(room.second);
    }

    long long depth = 8;

    for (long long i = 0; i < depth; i++)
    {
        map<char, Paths> newPaths;
        for (pair<char, vector<vector<char>>> room : recursiveRooms)
        {
            newPaths[room.first] = getPathsRecursive(room.second, pathsReal);
        }
        pathsReal = newPaths;
        /* code */
    }
    long long DIA = recursiveRooms['T'].size();
    cout << getDijkstraCost(recursiveRooms['T'], pathsReal, LEFT, RIGHT, pair(0, long(DIA / 2)), pair(DIA - 1, long(DIA / 2))) << '\n';

    return 0;
}