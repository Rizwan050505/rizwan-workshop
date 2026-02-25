#include<iostream>
using namespace std;


// Template 
template <typename T>
T add(T n1, T n2){
    if(n1>n2){
        return n1;
    }
    else{
        
     return n2;

    }

}


int main()
{
    cout<<"FOR MAXIMUM : "<<endl;
 cout<< add(10,20)<<endl;
 cout<< add(10.8,20.5)<<endl;

 return 0;

}