#include<iostream>
using namespace std;
class Employee{
    int id;
    string name;
    public:
    Employee(int i , string n){
        id=i;
        name = n;

    }
    void show(){
        cout<<"NAME : "<<name<<"\n"<<"ID : "<<id<<endl;

    }
};
int main(){
    Employee e1(101,"Rizzx");
    e1.show();
}