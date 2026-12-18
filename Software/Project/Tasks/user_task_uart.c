
#include "user_task_uart.h"
#include "printf.h"

#include "usart.h"
#include "string.h"

static uint8_t  s_rx_dma[RX_DMA_SIZE];
static uint16_t s_rx_old_pos = 0;

//日志打印函数
void log_printf(const char *fmt, ...)
{
    LogMsg_t msg;
    va_list ap;

    va_start(ap, fmt);
    int n = vsnprintf(msg.data, sizeof(msg.data), fmt, ap);
    va_end(ap);

    if (n <= 0) return;
    if (n >= (int)sizeof(msg.data)) {
        n = sizeof(msg.data) - 1;
        msg.data[n] = '\0';
    }
    msg.len = (uint16_t)n;

    osMessageQueuePut(LogPrintfHandle, &msg, 0, 0);

}

//串口发送任务
void UartTxTask(void *argument)
{
    LogMsg_t msg;
    (void)argument;

    for (;;) {
        if (osMessageQueueGet(LogPrintfHandle, &msg, NULL, osWaitForever) == osOK) {
            HAL_UART_Transmit(&huart1, (uint8_t *)msg.data, msg.len, 100);
        }
    }
}


//空闲中断回调
void HAL_UARTEx_RxEventCallback(UART_HandleTypeDef *huart, uint16_t Size)
{
    if (huart != &huart1 || UartRxSB == NULL) return;

    BaseType_t woken = pdFALSE;

    if (Size == RX_DMA_SIZE) {
        if (RX_DMA_SIZE > s_rx_old_pos) {
            xStreamBufferSendFromISR(UartRxSB,
                                     &s_rx_dma[s_rx_old_pos],
                                     (size_t)(RX_DMA_SIZE - s_rx_old_pos),
                                     &woken);
        }
        s_rx_old_pos = 0;
    } else if (Size > s_rx_old_pos) {
        xStreamBufferSendFromISR(UartRxSB,
                                 &s_rx_dma[s_rx_old_pos],
                                 (size_t)(Size - s_rx_old_pos),
                                 &woken);
        s_rx_old_pos = Size;
    } else if (Size < s_rx_old_pos) {
        if (RX_DMA_SIZE > s_rx_old_pos) {
            xStreamBufferSendFromISR(UartRxSB,
                                     &s_rx_dma[s_rx_old_pos],
                                     (size_t)(RX_DMA_SIZE - s_rx_old_pos),
                                     &woken);
        }
        if (Size > 0) {
            xStreamBufferSendFromISR(UartRxSB,
                                     &s_rx_dma[0],
                                     (size_t)Size,
                                     &woken);
        }
        s_rx_old_pos = Size;
    }
    portYIELD_FROM_ISR(woken);
}

//状态机
typedef enum {
    ST_HEAD = 0,
    ST_LEN,
    ST_PAYLOAD,
    //ST_CHECK,
    ST_TAIL,
} ParseState_t;

static ParseState_t s_st        = ST_HEAD;
static uint8_t      s_frame_len = 0;
static uint8_t      s_frame_idx = 0;

static uint8_t      s_frame_buf[CMD_MAX_PAYLOAD];

//测试，数据解析，格式：Head+LEN+Data+Check+Tail
static void parse_byte(uint8_t b)
{
    switch (s_st) {
    case ST_HEAD:
        if (b == 0xAA) s_st = ST_LEN;
        break;

    case ST_LEN:
        s_frame_len = b;
        s_frame_idx = 0;
        if (s_frame_len > sizeof(s_frame_buf)) { s_st = ST_HEAD; break; }
        s_st = (s_frame_len == 0) ? ST_TAIL : ST_PAYLOAD;
        break;

    case ST_PAYLOAD:
        s_frame_buf[s_frame_idx++] = b;
        if (s_frame_idx >= s_frame_len) s_st = ST_TAIL;
        break;
        
//    case ST_CHECK:
        
    case ST_TAIL:
        if (b == 0x55) {
            CmdMsg_t cmd;
            cmd.len = s_frame_len;
            memcpy(cmd.payload, s_frame_buf, s_frame_len);
            //led_toggle();
            log_printf("recv: %.*s\r\n", (int)cmd.len, (const char *)cmd.payload);
            //osMessageQueuePut(CmdRxHandle, &cmd, 0, 0);//解析出来的数据队列送到解析任务
        }
        s_st = ST_HEAD;
        break;
    }
}


//传输层：串口数据解析任务
void UartRxTask(void *argument)
{
    uint8_t buf[64];
    (void)argument;

    s_rx_old_pos = 0;
    HAL_UARTEx_ReceiveToIdle_DMA(&huart1, s_rx_dma, RX_DMA_SIZE);
    __HAL_DMA_DISABLE_IT(huart1.hdmarx, DMA_IT_HT);   /* 可选 */

    for (;;) {
        size_t n = xStreamBufferReceive(UartRxSB, buf, sizeof(buf), portMAX_DELAY);
        for (size_t i = 0; i < n; i++) {
            parse_byte(buf[i]);
        }
    }
}

