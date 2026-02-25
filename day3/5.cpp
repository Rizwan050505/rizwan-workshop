#include<iostream>
using namespace std;

// int arr[] = {10,20,30,40,50};

int main(){
    // int target_sum = 50;
    // for(int i=0;i<5 ;i++){
    //     for(int j=i+1; j<5 ;j++){
    //         if(arr[i] + arr[j] == target_sum){
    //             cout<<"Sum Founded : "<<arr[i]<< " " <<arr[j]<<endl;
    //         }
          
    //     }
    // }

    // ANOTHER METHOD
    
int arr[] = {10,20,30,40,50};

int size  = 5;
int left= 0;
int right=size-1;
int target = 50;

while(left<right){
    int sum = arr[left] + arr[right];
    if(sum == target){
        cout<<"numbers = "<<arr[right]<<" "<<arr[left]<<endl;
        left++;
        right--;
    }else if (sum < target){
            left++;
        }
        else{
            right--;
        }
    }
}

