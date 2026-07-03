#include <iostream>
#include <functional>

void save_with_global_func(const std::string &file_name)
{
    std::cout << "调用了全局函数，文件名为：" << file_name << std::endl;
}

class FileSave
{
public:
    void save_with_member_func(const std::string &file_name)
    {
        std::cout << "调用了成员函数，文件名为：" << file_name << std::endl;
    };
};

int main()
{
    FileSave file_save;
    auto save_with_lambda_func = [](const std::string &file_name) -> void
    {
        std::cout << "调用了匿名函数，文件名为：" << file_name << std::endl;
    };

    std::function<void(const std::string &)> save1 = save_with_global_func;
    std::function<void(const std::string &)> save2 = save_with_lambda_func;

    std::function<void(const std::string &)> save3 = std::bind(
        &FileSave::save_with_member_func,
        &file_save,
        std::placeholders::_1
    );

    save1("file.txt");
    save2("file.txt");
    save3("file.txt");

    return 0;
}

