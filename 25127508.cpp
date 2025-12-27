#include<iostream>
using namespace std;
int Mu(int a, int b){
    int res = 1;
    for(int i = 1; i<= 1; i++){
        res *= a;
    }
    return res;
}

double f(float n){
    float ans = Mu(-1,(n+1))* (n*n + n)/ (n*(n+1));
    return ans;
}
double tinhTong(int n){
    int sum = 0;
    for (int i = 1; i < n; i++)
    {
        sum += f(i);
    }
    return sum;
}
int findMax(const int temp[],int k,int i){
    int max = temp[i];
    int n = i;
    for ( i ; i < n+k; i++)
    {
        if (max<temp[i])
        {
            max = temp[i];
        }
    }
    return max;
}

void maxSlidingWindow(int nums[], int n, int k, int result[]){
    for(int i = 0;i<n-k+1;i++){
        result[i]=findMax(nums,k,i);
    }
}
int main(){
    //bai1
    int n;
    cin >> n;
    float ans = tinhTong(n);
    cout << ans;
    int nums[100] = {1, 3, -1, -3, 5, 3, 6, 7};
    n = 8;
    int k = 3;
    int result[100];
    maxSlidingWindow(nums,n,k,result);
    return 0;

}
