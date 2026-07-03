#include <cpp-httplib/httplib.h>
#include <iostream>
#include <thread>
#include <chrono>
#include <functional>

class Download
{
public:
    void download(const std::string &host, const std::string &path, const std::function<void(const std::string &, const std::string &, const std::string &)> &callback)
    {
        std::cout << "线程 ID:" << std::this_thread::get_id() << "路径：" << host << path << std::endl;
        httplib::Client client(host);
        auto response = client.Get(path);

        if (response && response->status == 200)
        {
            callback(host, path, response->body);
        }
    }

    void start_download(const std::string &host, const std::string &path, const std::function<void(const std::string &, const std::string &, const std::string &)> &callback)
    {
        auto download_func = std::bind(&Download::download, this, std::placeholders::_1, std::placeholders::_2, std::placeholders::_3);
        // std::function<void(const std::string &, const std::string &, const std::function<void(const std::string &, const std::string &, const std::string &)> &)> download_func = std::bind(&Download::download, this, std::placeholders::_1, std::placeholders::_2, std::placeholders::_3);

        std::thread download_thread(download_func, host, path, callback);
        download_thread.detach();
    }
};

int main()
{
    Download download;
    auto download_finish_callback = [](const std::string &host, const std::string &path, const std::string &result) {
        std::cout << "路径：" << host << path << " 下载完成！" << "文件内容长度：" << result.length() << " 内容为：" << result << std::endl;
    };
    
    download.start_download("http://localhost:8000", "/tmp1.txt", download_finish_callback);
    download.start_download("http://localhost:8000", "/tmp2.txt", download_finish_callback);
    download.start_download("http://localhost:8000", "/tmp3.txt", download_finish_callback);

    std::this_thread::sleep_for(std::chrono::milliseconds(1000*1));
    return 0;
}
