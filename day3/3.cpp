#include<iostream>
using namespace std;

namespace first{
    
void display(){
    cout<<"Rizwan"<<endl;
}
}

namespace second{
    void display(){
    cout<<"Sheikh"<<endl;
}
}




int main()
{
   first ::display();
   second ::display();

  return 0;
}


