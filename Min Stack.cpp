#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); 
    cin.tie(nullptr);

    int N;
    cin >> N;

    stack<long long> box;  // stack to store book ids

    for (int i = 0; i < N; i++) {
        int x;
        cin >> x;
        if (x == 1) {
            long long id;
            cin >> id;
            box.push(id);
        } else if (x == 2) {
            if (!box.empty()) {
                cout << box.top() << "\n";
                box.pop();
            } else {
                cout << -1 << "\n";
            }
        }
    }
    return 0;
}
