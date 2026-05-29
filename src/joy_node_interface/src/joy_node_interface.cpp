#include "joy_node_interface/joy_node_interface.hpp"

CommandInterface::CommandInterface()
: Node("joy_node_interface")
{
  std::cout << "CommandInterface class is established." << std::endl;

  // pub
  ee_vel_pub_ = this->create_publisher<std_msgs::msg::Float64MultiArray>("ee_vel_cmd", 10);

  // sub
  joy_sub_ = this->create_subscription<sensor_msgs::msg::Joy>(
      "/joy", 10, std::bind(&CommandInterface::joyCallback, this, std::placeholders::_1));
  
  // timer
  timer_ = this->create_wall_timer(std::chrono::milliseconds(100), std::bind(&CommandInterface::timerCallback, this));  

  input_joy_cmd.buttons = {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0};
  input_joy_cmd.axes = {0, 0, 0, 0, 0, 0, 0, 0};

}

void CommandInterface::joyCallback(const sensor_msgs::msg::Joy & joy_cmd)
{
    input_joy_cmd = joy_cmd;
}

void CommandInterface::timerCallback()
{
  bool square_button_pressed = input_joy_cmd.buttons.at(3) == 1;
  double v_max = 0.25; // Set the maximum velocity
    
  if (square_button_pressed) {
      double vx = v_max * -input_joy_cmd.axes.at(0);
      double vy = v_max * input_joy_cmd.axes.at(1);
      double omega = v_max * input_joy_cmd.axes.at(3);

      std_msgs::msg::Float64MultiArray vel_msg;
      vel_msg.data.resize(3);

      vel_msg.data[0] = vx;
      vel_msg.data[1] = vy;
      vel_msg.data[2] = omega;

      ee_vel_pub_->publish(vel_msg);
    }


    
}


int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  auto node = std::make_shared<CommandInterface>();
  rclcpp::spin(node);
  node.reset();
  rclcpp::shutdown();

  return 0;
}