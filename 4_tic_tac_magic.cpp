#include<bits/stdc++.h>
using namespace std;

// The magic square positions are mapped to these grid positions
int magicSquare[3][3] = {
    {8, 1, 6},
    {3, 5, 7},
    {4, 9, 2}
};

vector<int> playerMoves[2];

bool isWinning(vector<int>& moves) {
    if (moves.size() < 3) return false;
    for (int i = 0; i < moves.size(); ++i) {
        for (int j = i + 1; j < moves.size(); ++j) {
            for (int k = j + 1; k < moves.size(); ++k) {
                if (moves[i] + moves[j] + moves[k] == 15) {
                    return true;
                }
            }
        }
    }
    return false;
}

// Function to print the current state of the board
void printBoard(vector<int>& player1, vector<int>& player2) {
    for (int i = 0; i < 3; ++i) {
        for (int j = 0; j < 3; ++j) {
            int move = magicSquare[i][j];
            if (find(player1.begin(), player1.end(), move) != player1.end()) {
                cout << "X ";
            } else if (find(player2.begin(), player2.end(), move) != player2.end()) {
                cout << "O ";
            } else {
                int gridPosition = i * 3 + j + 1; // Calculate grid position from 1-9
                cout << gridPosition << " ";
            }
        }
        cout << endl;
    }
}

int main() {
    vector<int> availableMoves = {1, 2, 3, 4, 5, 6, 7, 8, 9};
    int currentPlayer = 0;

    while (!availableMoves.empty()) {
        printBoard(playerMoves[0], playerMoves[1]);

        int move;
        cout << "Player " << (currentPlayer + 1) << "'s turn. Enter move (1-9): ";
        cin >> move;

        if (move < 1 || move > 9 || find(availableMoves.begin(), availableMoves.end(), move) == availableMoves.end()) {
            cout << "Invalid move! Try again.\n";
            continue;
        }

        // Map user input (1-9) to the corresponding magic square value
        int row = (move - 1) / 3;
        int col = (move - 1) % 3;
        int magicValue = magicSquare[row][col];

        playerMoves[currentPlayer].push_back(magicValue);
        availableMoves.erase(remove(availableMoves.begin(), availableMoves.end(), move), availableMoves.end());

        if (isWinning(playerMoves[currentPlayer])) {
            printBoard(playerMoves[0], playerMoves[1]);
            cout << "Player " << (currentPlayer + 1) << " wins!\n";
            break;
        }

        currentPlayer = 1 - currentPlayer;

        if (availableMoves.empty()) {
            printBoard(playerMoves[0], playerMoves[1]);
            cout << "It's a draw!\n";
        }
    }

    return 0;
}
