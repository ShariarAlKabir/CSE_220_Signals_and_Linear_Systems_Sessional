#include<bits/stdc++.h>
using namespace std;

int main() {
    vector<int> vec;
    int a, b,n;
    cin>>n;
    for(int i=0;i<n;i++){
        cin>>a>>b;
        vec.push_back(b-a);
    }
    for(int i=0;i<n;i++){
        cout<<vec[i]<<endl;
    }

    return 0;
}
