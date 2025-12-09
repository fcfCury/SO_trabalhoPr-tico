#include <iostream>
#include <vector>
#include <queue>
#include <set>
#include <map>
#include <algorithm>
#include <ctime>
#include <cstdlib>
#include <chrono>

using namespace std;

int M, V, P, N;
string A;
int tamPag, numFrames, tamSwap;

pair<int, set<int>> fifo(vector<int>& req) {
    vector<int> mem;
    queue<int> fila;
    set<int> presente, swap;
    int pf = 0;
    
    for (int pag : req) {
        if (presente.count(pag) == 0) {
            pf++;
            if ((int)mem.size() < numFrames) {
                mem.push_back(pag);
                fila.push(pag);
                presente.insert(pag);
            } else {
                int vit = fila.front();
                fila.pop();
                presente.erase(vit);
                
                for (int& f : mem) {
                    if (f == vit) {
                        f = pag;
                        break;
                    }
                }
                
                swap.insert(vit);
                fila.push(pag);
                presente.insert(pag);
                swap.erase(pag);
            }
        }
    }
    return {pf, swap};
}

pair<int, set<int>> aleatorio(vector<int>& req) {
    vector<int> mem;
    set<int> presente, swap;
    int pf = 0;
    
    for (int pag : req) {
        if (presente.count(pag) == 0) {
            pf++;
            if ((int)mem.size() < numFrames) {
                mem.push_back(pag);
                presente.insert(pag);
            } else {
                int idx = rand() % mem.size();
                int vit = mem[idx];
                presente.erase(vit);
                mem[idx] = pag;
                swap.insert(vit);
                presente.insert(pag);
                swap.erase(pag);
            }
        }
    }
    return {pf, swap};
}

pair<int, set<int>> lru(vector<int>& req) {
    vector<int> mem;
    set<int> presente, swap;
    map<int, int> ultimo;
    int pf = 0;
    
    for (size_t i = 0; i < req.size(); i++) {
        int pag = req[i];
        if (presente.count(pag) == 0) {
            pf++;
            if ((int)mem.size() < numFrames) {
                mem.push_back(pag);
                presente.insert(pag);
            } else {
                int lruPag = mem[0], menorT = ultimo[mem[0]];
                for (int p : mem) {
                    if (ultimo[p] < menorT) {
                        menorT = ultimo[p];
                        lruPag = p;
                    }
                }
                presente.erase(lruPag);
                for (int& f : mem) {
                    if (f == lruPag) {
                        f = pag;
                        break;
                    }
                }
                swap.insert(lruPag);
                presente.insert(pag);
                swap.erase(pag);
                ultimo.erase(lruPag);
            }
        }
        ultimo[pag] = i;
    }
    return {pf, swap};
}

pair<int, set<int>> otimo(vector<int>& req) {
    vector<int> mem;
    set<int> presente, swap;
    int pf = 0;
    
    for (size_t i = 0; i < req.size(); i++) {
        int pag = req[i];
        if (presente.count(pag) == 0) {
            pf++;
            if ((int)mem.size() < numFrames) {
                mem.push_back(pag);
                presente.insert(pag);
            } else {
                int vit = -1, maxD = -1;
                for (int p : mem) {
                    int prox = -1;
                    for (size_t j = i + 1; j < req.size(); j++) {
                        if (req[j] == p) {
                            prox = j;
                            break;
                        }
                    }
                    if (prox == -1) {
                        vit = p;
                        break;
                    }
                    if (prox > maxD) {
                        maxD = prox;
                        vit = p;
                    }
                }
                presente.erase(vit);
                for (int& f : mem) {
                    if (f == vit) {
                        f = pag;
                        break;
                    }
                }
                swap.insert(vit);
                presente.insert(pag);
                swap.erase(pag);
            }
        }
    }
    return {pf, swap};
}

void processar(int num, vector<int>& seq) {
    cout << endl << num << endl << endl;
    for (size_t i = 0; i < seq.size(); i++) {
        if (i > 0) cout << " ";
        cout << seq[i];
    }
    cout << endl;
    
    string pol[] = {"FIFO", "RAND", "LRU", "MIN"};
    for (int p = 0; p < 4; p++) {
        auto t1 = chrono::high_resolution_clock::now();
        pair<int, set<int>> res;
        
        if (p == 0) res = fifo(seq);
        else if (p == 1) res = aleatorio(seq);
        else if (p == 2) res = lru(seq);
        else res = otimo(seq);
        
        auto t2 = chrono::high_resolution_clock::now();
        int tempo = chrono::duration_cast<chrono::seconds>(t2 - t1).count();
        
        cout << pol[p] << endl << tempo << endl << res.first << endl;
        bool first = true;
        for (int pg : res.second) {
            if (!first) cout << " ";
            cout << pg;
            first = false;
        }
        cout << endl;
    }
}

int main() {
    srand(time(NULL));
    cin >> M >> V >> A >> P >> N;
    
    tamPag = V / P;
    numFrames = M / tamPag;
    tamSwap = V - M;
    
    cout << tamPag << endl << numFrames << endl << tamSwap << endl;
    
    for (int i = 0; i < N; i++) {
        int R;
        cin >> R;
        vector<int> seq(R);
        for (int j = 0; j < R; j++) {
            cin >> seq[j];
        }
        processar(i + 1, seq);
    }
    
    return 0;
}
