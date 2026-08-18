#include <iostream>
using namespace std;

const int BOARD_SIZE = 5;
char gameBoard[BOARD_SIZE][BOARD_SIZE];

void setupBoard() {
    for (int row = 0; row < BOARD_SIZE; row++) {
        for (int col = 0; col < BOARD_SIZE; col++) {
            if ((row == 0 && col == 0) || (row == 0 && col == 4) || (row == 4 && col == 0) || (row == 4 && col == 4)) {
                gameBoard[row][col] = '-';
            } else if (row >= 1 && row <= 3 && col >= 1 && col <= 3) {
                gameBoard[row][col] = '-';
            } else {
                gameBoard[row][col] = ' ';
            }
        }
    }
}

void displayBoard() {
    for (int row = 0; row < BOARD_SIZE; row++) {
        for (int col = 0; col < BOARD_SIZE; col++) {
            cout << gameBoard[row][col] << " ";
        }
        cout << endl;
    }
}

bool hasWon(char player) {
    for (int i = 1; i <= 3; i++) {
        if ((gameBoard[i][1] == player && gameBoard[i][2] == player && gameBoard[i][3] == player) ||
            (gameBoard[1][i] == player && gameBoard[2][i] == player && gameBoard[3][i] == player)) {
            return true;
        }
    }

    if ((gameBoard[1][1] == player && gameBoard[2][2] == player && gameBoard[3][3] == player) ||
        (gameBoard[1][3] == player && gameBoard[2][2] == player && gameBoard[3][1] == player) ||
        (gameBoard[0][0] == player && gameBoard[1][1] == player && gameBoard[2][2] == player) ||
        (gameBoard[2][2] == player && gameBoard[3][3] == player && gameBoard[4][4] == player) ||
        (gameBoard[0][4] == player && gameBoard[1][3] == player && gameBoard[2][2] == player) ||
        (gameBoard[2][2] == player && gameBoard[3][1] == player && gameBoard[4][0] == player)) {
        return true;
    }

    return false;
}

bool boardIsFull() {
    for (int row = 0; row < BOARD_SIZE; row++) {
        for (int col = 0; col < BOARD_SIZE; col++) {
            if (gameBoard[row][col] == '-') {
                return false;
            }
        }
    }
    return true;
}

void runGame() {
    char currentPlayer = 'X';
    bool winnerFound = false;

    while (!winnerFound && !boardIsFull()) {
        displayBoard();
        int row, col;

        cout << "Player " << currentPlayer << ", choose your move, Input (row , col) separated by spaces: ";
        cin >> row >> col;

        if (row < 0 || row >= BOARD_SIZE || col < 0 || col >= BOARD_SIZE || gameBoard[row][col] != '-') {
            cout << "Move is not allowed ! Please select a valid position." << endl;
            continue;
        }

        gameBoard[row][col] = currentPlayer;

        if (hasWon(currentPlayer)) {
            winnerFound = true;
            displayBoard();
            cout << "Game Over! Player " << currentPlayer << " wins!" << endl;
        } else {
            currentPlayer = (currentPlayer == 'X') ? 'O' : 'X';
        }
    }

    if (!winnerFound) {
        displayBoard();
        cout << "Amazing , The game is a draw!" << endl;
    }
}

int main() {
    setupBoard();
    runGame();
    return 0;
}
