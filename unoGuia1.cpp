/*#include <iostream>
#include <ctime>
using namespace std;

int main(){
    int m,n, arearect, i;
    double R1, R2;
    cin>>n;
    m=0;
    arearect = 6;
    srand(time(NULL));

    int contador=1;

    for(i=1;i<=n;i++){
        R1 = rand();
        while (R1 > 0) {
            R1 /= 10;
            contador++;
        }
        switch(contador){
        case 1:
            R1/=10;
            cout<<R1<<endl;break;
        case 2:
            R1/=100;
            cout<<R1<<endl;break;
        case 3:
            R1/=1000;
            cout<<R1<<endl;break;
        case 4:
            R1/=10000;
            cout<<R1<<endl;break;
        case 5:
            R1/=100000;
            cout<<R1<<endl;break;
        default:
            cout<<"no es numero ";
        }
    }
return 0;
}
*/

#include <iostream>
#include <ctime>
#include <cstdlib>
#include <math.h>

using namespace std;

int main() {
    int n, i, arearect = 6;
    double R1,R2;

    cin >> n;
    srand(time(NULL));

    double x, y, f, m,t;

    for (i = 1; i <= n; i++) {
        R1 = (double)rand() / RAND_MAX;
        R2 = (double)rand() / RAND_MAX;
        cout << R1 << endl;
        cout << R2 << endl;

        x = -1+2*R1;
        y = 3*R2;
        f = pow(3,x);

        if(y<f){
            m++;
            t = 1;
        }else{
            t = 0 ;
        }
        cout<<"i: "<<i<<" x: "<<x<<" y: "<<y<<" f: "<<f<<" t: "<<t<<endl;
    }

    double area = (m/n)*arearect;
    cout<<endl<<area<<endl;
    return 0;
}
