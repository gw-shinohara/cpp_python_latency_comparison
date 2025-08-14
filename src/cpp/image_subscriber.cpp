#include "rclcpp/rclcpp.hpp"
#include "rclcpp_components/register_node_macro.hpp"
#include "sensor_msgs/msg/image.hpp"
#include <memory>

// ★ 1. 作成したカスタムメッセージのヘッダーをインクルード
#include "cpp_python_latency_comparison/msg/latency.hpp"

namespace cpp_latency
{
class ImageSubscriber : public rclcpp::Node
{
public:
  explicit ImageSubscriber(const rclcpp::NodeOptions & options)
  : Node("image_subscriber", options)
  {
    auto qos = rclcpp::QoS(1).best_effort();

    subscription_ = this->create_subscription<sensor_msgs::msg::Image>(
      "image_topic", qos, std::bind(&ImageSubscriber::topic_callback, this, std::placeholders::_1));

    // ★ 2. レイテンシ配信用に新しいPublisherを作成
    latency_publisher_ = this->create_publisher<cpp_python_latency_comparison::msg::Latency>("/latency_data", 10);
  }

private:
  void topic_callback(const std::unique_ptr<sensor_msgs::msg::Image> &msg)
  {
    auto now = this->get_clock()->now();
    auto stamp = msg->header.stamp;
    auto latency = now - stamp;

    // ★ 3. 新しいメッセージを作成してレイテンシを格納
    auto latency_msg = cpp_python_latency_comparison::msg::Latency();
    latency_msg.latency_ms = latency.seconds() * 1000.0;
    latency_msg.measurement_stamp = now;

    // ★ 4. メッセージをパブリッシュ
    latency_publisher_->publish(latency_msg);

    // 元のログ出力は不要であればコメントアウトしても良い
    // RCLCPP_INFO(this->get_logger(), "Latency: %.3f ms", latency_msg.latency_ms);
  }
  rclcpp::Subscription<sensor_msgs::msg::Image>::SharedPtr subscription_;
  // ★ 5. Publisherのメンバ変数を追加
  rclcpp::Publisher<cpp_python_latency_comparison::msg::Latency>::SharedPtr latency_publisher_;
};
}  // namespace cpp_latency

RCLCPP_COMPONENTS_REGISTER_NODE(cpp_latency::ImageSubscriber)

#ifdef STANDALONE
int main(int argc, char * argv[])
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<cpp_latency::ImageSubscriber>(rclcpp::NodeOptions()));
  rclcpp::shutdown();
  return 0;
}
#endif
