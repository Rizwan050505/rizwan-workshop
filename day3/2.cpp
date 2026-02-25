#include<iostream>
using namespace std;
int global_v;

void do_something(){
    global_v=0;

}
int main()
{
    global_v=1;
    do_something();

    if(global_v=2){
        cout<<"No Threat";
    }
    else{
        cout<<"Threat";
    }

  return 0;
}