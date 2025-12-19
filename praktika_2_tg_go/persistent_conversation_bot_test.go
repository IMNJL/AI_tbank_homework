package main

import (
	"testing"

	"github.com/go-telegram-bot-api/telegram-bot-api/v5"
)

type MockBotAPI struct{}

func (m *MockBotAPI) Send(c tgbotapi.Chattable) (tgbotapi.Message, error) {
	return tgbotapi.Message{}, nil
}

func TestHandleMessage(t *testing.T) {
	mockBot := &MockBotAPI{}
	userData := &UserData{Data: make(map[string]string)}
	message := &tgbotapi.Message{Text: "/start", Chat: &tgbotapi.Chat{ID: 12345}}

	handleMessage(mockBot, message, userData)

	if userData.State != "CHOOSING" {
		t.Errorf("Expected state to be CHOOSING, got %v", userData.State)
	}
}