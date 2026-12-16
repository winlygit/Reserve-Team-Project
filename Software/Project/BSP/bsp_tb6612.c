#include "bsp_tb6612.h"
#include "tim.h"


static const MotorConfig motor_FL = {
    .htim        = &htim1,
    .pwm_channel = TIM_CHANNEL_1,
    .invert      = 1,
    .in1_port    = GPIOB,
    .in1_pin     = GPIO_PIN_13,//需更新/////////
    .in2_port    = GPIOB,
    .in2_pin     = GPIO_PIN_12,
};

static const MotorConfig motor_FR = {
    .htim        = &htim1,
    .pwm_channel = TIM_CHANNEL_2,
    .invert      = 1,
    .in1_port    = GPIOB,
    .in1_pin     = GPIO_PIN_13,//需更新/////////
    .in2_port    = GPIOB,
    .in2_pin     = GPIO_PIN_12,
};

static const MotorConfig motor_RL = {
    .htim        = &htim1,
    .pwm_channel = TIM_CHANNEL_3,
    .invert      = 1,
    .in1_port    = GPIOB,
    .in1_pin     = GPIO_PIN_13,//需更新/////////
    .in2_port    = GPIOB,
    .in2_pin     = GPIO_PIN_12,
};

static const MotorConfig motor_RR = {
    .htim        = &htim1,
    .pwm_channel = TIM_CHANNEL_4,
    .invert      = 1,
    .in1_port    = GPIOB,
    .in1_pin     = GPIO_PIN_13,//需更新/////////
    .in2_port    = GPIOB,
    .in2_pin     = GPIO_PIN_12,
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



//便捷封装
void Motor_SetFL(int32_t pwm)  { Motor_SetDuty(&motor_FL,  pwm); }
void Motor_SetFR(int32_t pwm)  { Motor_SetDuty(&motor_FR,  pwm); }
void Motor_SetRL(int32_t pwm)  { Motor_SetDuty(&motor_RL,  pwm); }
void Motor_SetRR(int32_t pwm)  { Motor_SetDuty(&motor_RR,  pwm); }

void Motor_BrakeFL(void)  { Motor_Brake(&motor_FL);  }
void Motor_BrakeFR(void)  { Motor_Brake(&motor_FR);  }
void Motor_BrakeRL(void)  { Motor_Brake(&motor_RL);  }
void Motor_BrakeRR(void)  { Motor_Brake(&motor_RR);  }

void Motor_CoastFL(void)  { Motor_Coast(&motor_FL);  }
void Motor_CoastFR(void)  { Motor_Coast(&motor_FR);  }
void Motor_CoastRL(void)  { Motor_Coast(&motor_RL);  }
void Motor_CoastRR(void)  { Motor_Coast(&motor_RR);  }

void Motor_BrakeAll(void) { Motor_BrakeFL(); Motor_BrakeFR(); Motor_BrakeRL(); Motor_BrakeRR(); }
void Motor_CoastAll(void) { Motor_CoastFL(); Motor_CoastFR(); Motor_CoastRL(); Motor_CoastRR(); }

//Global
void Motor_DisableAll(void)
{
    HAL_GPIO_WritePin(STBY_PORT, STBY_PIN, GPIO_PIN_RESET);
}

void Motor_EnableAll(void)
{
    HAL_GPIO_WritePin(STBY_PORT, STBY_PIN, GPIO_PIN_SET);
}

//Init
void Motor_Init(void)
{
    HAL_TIM_PWM_Start(motor_FL.htim,  motor_FL.pwm_channel);
    HAL_TIM_PWM_Start(motor_FR.htim,  motor_FR.pwm_channel);
    HAL_TIM_PWM_Start(motor_RL.htim,  motor_RL.pwm_channel);
    HAL_TIM_PWM_Start(motor_RR.htim,  motor_RR.pwm_channel);
    
    //Motor_EnableAll();
    Motor_CoastAll();
}
void Wheel_SetSpeed_test(int32_t FL_speed, int32_t FR_speed, int32_t RL_speed, int32_t RR_speed)//范围：-7200~7200，开环
{
    Motor_SetFL(FL_speed);
    Motor_SetFR(FR_speed);
    Motor_SetRL(RL_speed);
    Motor_SetRR(RR_speed);
}


