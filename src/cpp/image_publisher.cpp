#include "rclcpp/rclcpp.hpp"
#include "rclcpp_components/register_node_macro.hpp"
#include "sensor_msgs/msg/image.hpp"
#include <memory>

namespace cpp_latency
{
// NodeOptionsを受け取るコンストラクタを持つクラスは変更なし
class ImagePublisher : public rclcpp::Node
{
public:
  explicit ImagePublisher(const rclcpp::NodeOptions & options)
  : Node("image_publisher", options)
  {
    publisher_ = this->create_publisher<sensor_msgs::msg::Image>("image_topic", 10);
    timer_ = this->create_wall_timer(
      std::chrono::milliseconds(100), std::bind(&ImagePublisher::timer_callback, this));
    dummy_data_.resize(1024 * 768 * 3);
  }

private:
  void timer_callback()
  {
    auto msg = std::make_unique<sensor_msgs::msg::Image>();
    msg->header.stamp = this->get_clock()->now();
    msg->data = dummy_data_;
    publisher_->publish(std::move(msg));
  }
  rclcpp::Publisher<sensor_msgs::msg::Image>::SharedPtr publisher_;
  rclcpp::TimerBase::SharedPtr timer_;
  std::vector<uint8_t> dummy_data_;
};
}  // namespace cpp_latency

// このクラスをコンポーネントとして登録
RCLCPP_COMPONENTS_REGISTER_NODE(cpp_latency::ImagePublisher)


// STANDALONEフラグが定義されている場合のみ、以下のmain関数をコンパイルする
#ifdef STANDALONE
int main(int argc, char * argv[])
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<cpp_latency::ImagePublisher>(rclcpp::NodeOptions()));
  rclcpp::shutdown();
  return 0;
}
#endif
