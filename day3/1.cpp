#include<iostream>
using namespace std;
void hello();
void bye();

int main()
{
    hello();
  return 0;
}
void hello(){
    cout<<"Hello"<<endl;
    bye();
}

void bye(){

    cout<<"Bye"<<endl;
    hello();
}