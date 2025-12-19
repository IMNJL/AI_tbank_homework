package main

import (
	"log"
	"os"
	"sync"

	"github.com/joho/godotenv"
	"github.com/go-telegram-bot-api/telegram-bot-api/v5"
)

type BotAPI interface {
	Send(c tgbotapi.Chattable) (tgbotapi.Message, error)
}

type UserData struct {
	Data   map[string]string
	Mutex  sync.Mutex
	State  string
	Choice string
}

func (u *UserData) GetFacts() string {
	u.Mutex.Lock()
	defer u.Mutex.Unlock()
	facts := ""
	for key, value := range u.Data {
		facts += key + " - " + value + "\n"
	}
	return facts
}

func (u *UserData) SetFact(key, value string) {
	u.Mutex.Lock()
	defer u.Mutex.Unlock()
	u.Data[key] = value
}

func main() {
	// Load .env file
	if err := godotenv.Load(".env"); err != nil {
		log.Fatal("Error loading .env file")
	}

	token := os.Getenv("TELEGRAM_BOT_TOKEN")
	if token == "" {
		log.Fatal("TELEGRAM_BOT_TOKEN is not set")
	}

	bot, err := tgbotapi.NewBotAPI(token)
	if err != nil {
		log.Panic(err)
	}

	bot.Debug = true
	log.Printf("Authorized on account %s", bot.Self.UserName)

	updateConfig := tgbotapi.NewUpdate(0)
	updateConfig.Timeout = 60

	updates := bot.GetUpdatesChan(updateConfig)

	userData := &UserData{Data: make(map[string]string)}

	for update := range updates {
		if update.Message != nil {
			handleMessage(bot, update.Message, userData)
		}
	}
}

func handleMessage(bot BotAPI, message *tgbotapi.Message, userData *UserData) {
	switch message.Text {
	case "/start":
		response := "Hi! My name is Doctor Botter."
		if len(userData.Data) > 0 {
			response += " You already told me your "
			for key := range userData.Data {
				response += key + ", "
			}
			response += "Why don't you tell me something more about yourself?"
		} else {
			response += " I will hold a more complex conversation with you. Why don't you tell me something about yourself?"
		}
		msg := tgbotapi.NewMessage(message.Chat.ID, response)
		bot.Send(msg)
		userData.State = "CHOOSING"
	case "/show_data":
		response := "Here is what I know about you:\n" + userData.GetFacts()
		msg := tgbotapi.NewMessage(message.Chat.ID, response)
		bot.Send(msg)
	case "/done":
		response := "I learned these facts about you:\n" + userData.GetFacts() + "Until next time!"
		msg := tgbotapi.NewMessage(message.Chat.ID, response)
		bot.Send(msg)
		userData.State = "DONE"
	default:
		if userData.State == "CHOOSING" {
			response := "What category does this belong to?"
			msg := tgbotapi.NewMessage(message.Chat.ID, response)
			bot.Send(msg)
			userData.Choice = message.Text
			userData.State = "TYPING_REPLY"
		} else if userData.State == "TYPING_REPLY" {
			userData.SetFact(userData.Choice, message.Text)
			response := "Neat! Just so you know, this is what you already told me:\n" + userData.GetFacts()
			msg := tgbotapi.NewMessage(message.Chat.ID, response)
			bot.Send(msg)
			userData.State = "CHOOSING"
		}
	}
}