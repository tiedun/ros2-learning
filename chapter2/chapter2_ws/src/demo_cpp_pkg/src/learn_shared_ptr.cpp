#include <iostream>
#include <memory>

using namespace std;

int main() 
{
    shared_ptr p1 = make_shared<string>("这是个字符串！");
    cout << "p1 的引用计数为： " << p1.use_count() << "，指向的内存地址为： " << p1.get() << "，内容为：" << p1->c_str() << std::endl;
    cout << "===============================" << endl;
    
    shared_ptr p2 = p1;
    cout << "p1 的引用计数为： " << p1.use_count() << "，指向的内存地址为： " << p1.get() << "，内容为：" << p1->c_str() << std::endl;
    cout << "p2 的引用计数为： " << p2.use_count() << "，指向的内存地址为： " << p2.get() << "，内容为：" << p2->c_str() << std::endl;
    cout << "===============================" << endl;

    p1.reset();
    cout << "p1 执行 reset()" << endl;
    cout << "p1 的引用计数为： " << p1.use_count() << "，指向的内存地址为： " << p1.get() << std::endl;
    cout << "p2 的引用计数为： " << p2.use_count() << "，指向的内存地址为： " << p2.get() << "，内容为：" << p2->c_str() << std::endl;

    return 0;
}
