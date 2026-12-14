#include "bsp_tb6612.h"
#include "tim.h"

static const MotorConfig s_motor_left = {
    .htim        = &htim1,
    .pwm_channel = TIM_CHANNEL_4,
    .invert      = 1,
    .in1_port    = GPIOB,
    .in1_pin     = GPIO_PIN_13,
    .in2_port    = GPIOB,
    .in2_pin     = GPIO_PIN_12,
};

static const MotorConfig s_motor_right = {
    .htim        = &htim1,
    .pwm_channel = TIM_CHANNEL_2,
    .invert      = 1,
    .in1_port    = GPIOA,
    .in1_pin     = GPIO_PIN_6,
    .in2_port    = GPIOA,
    .in2_pin     = GPIO_PIN_7,
};


void Motor_SetDuty(const MotorConfig *cfg, int32_t pwm)
{
    if (pwm > 0 && pwm < PWM_DEADZONE)  pwm = PWM_DEADZONE;
    if (pwm < 0 && pwm > -PWM_DEADZONE) pwm = -PWM_DEADZONE;
    if (pwm > PWM_MAX)  pwm = PWM_MAX;
    if (pwm < -PWM_MAX) pwm = -PWM_MAX;

    if (pwm == 0)
    {
        HAL_GPIO_WritePin(cfg->in1_port, cfg->in1_pin, GPIO_PIN_RESET);
        HAL_GPIO_WritePin(cfg->in2_port, cfg->in2_pin, GPIO_PIN_RESET);
        __HAL_TIM_SET_COMPARE(cfg->htim, cfg->pwm_channel, 0);
        return;
    }

    uint8_t  forward  = (pwm > 0);
    uint32_t duty     = (uint32_t)(forward ? pwm : -pwm);
    uint8_t  in1_high = forward ^ (cfg->invert < 0);   // invert<0 时交换 IN1/IN2

    HAL_GPIO_WritePin(cfg->in1_port, cfg->in1_pin, in1_high ? GPIO_PIN_SET : GPIO_PIN_RESET);
    HAL_GPIO_WritePin(cfg->in2_port, cfg->in2_pin, in1_high ? GPIO_PIN_RESET : GPIO_PIN_SET);
    __HAL_TIM_SET_COMPARE(cfg->htim, cfg->pwm_channel, duty);
}


void Motor_Brake(const MotorConfig *cfg)
{
    HAL_GPIO_WritePin(cfg->in1_port, cfg->in1_pin, GPIO_PIN_SET);
    HAL_GPIO_WritePin(cfg->in2_port, cfg->in2_pin, GPIO_PIN_SET);
    __HAL_TIM_SET_COMPARE(cfg->htim, cfg->pwm_channel, 0);
}


void Motor_Coast(const MotorConfig *cfg)
{
    HAL_GPIO_WritePin(cfg->in1_port, cfg->in1_pin, GPIO_PIN_RESET);
    HAL_GPIO_WritePin(cfg->in2_port, cfg->in2_pin, GPIO_PIN_RESET);
    __HAL_TIM_SET_COMPARE(cfg->htim, cfg->pwm_channel, 0);
}

//Init
void Motor_Init(void)
{
    HAL_TIM_PWM_Start(s_motor_left.htim,  s_motor_left.pwm_channel);
    HAL_TIM_PWM_Start(s_motor_right.htim, s_motor_right.pwm_channel);
    //Motor_EnableAll();
    Motor_CoastAll();
}

//便捷封装
void Motor_LeftSet(int32_t pwm)  { Motor_SetDuty(&s_motor_left,  pwm); }
void Motor_RightSet(int32_t pwm) { Motor_SetDuty(&s_motor_right, pwm); }

void Motor_LeftBrake(void)  { Motor_Brake(&s_motor_left);  }
void Motor_RightBrake(void) { Motor_Brake(&s_motor_right); }
void Motor_LeftCoast(void)  { Motor_Coast(&s_motor_left);  }
void Motor_RightCoast(void) { Motor_Coast(&s_motor_right); }

void Motor_BrakeAll(void) { Motor_LeftBrake(); Motor_RightBrake(); }
void Motor_CoastAll(void) { Motor_LeftCoast(); Motor_RightCoast(); }

//Global
void Motor_DisableAll(void)
{
    HAL_GPIO_WritePin(STBY_PORT, STBY_PIN, GPIO_PIN_RESET);
}

void Motor_EnableAll(void)
{
    HAL_GPIO_WritePin(STBY_PORT, STBY_PIN, GPIO_PIN_SET);
}



