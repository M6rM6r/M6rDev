package main

import (
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"sync"
)

/**
 * M6r Notification Microservice
 * High-performance, concurrent dispatch layer.
 */

type Notification struct {
	Target  string `json:"target"`
	Type    string `json:"type"`
	Content string `json:"content"`
}

func dispatchNotification(n Notification, wg *sync.WaitGroup) {
	defer wg.Done()
	// Logic for SMTP, WhatsApp, or Push notification
	fmt.Printf("[ DISPATCHING ] To: %s | Type: %s\n", n.Target, n.Type)
}

func handleNotify(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodPost {
		http.Error(w, "Method not allowed", http.StatusMethodNotAllowed)
		return
	}

	var notifications []Notification
	if err := json.NewDecoder(r.Body).Decode(&notifications); err != nil {
		http.Error(w, "Invalid request body", http.StatusBadRequest)
		return
	}

	var wg sync.WaitGroup
	for _, n := range notifications {
		wg.Add(1)
		go dispatchNotification(n, &wg)
	}
	wg.Wait()

	w.WriteHeader(http.StatusAccepted)
	json.NewEncoder(w).Encode(map[string]string{"status": "dispatched"})
}

func main() {
	http.HandleFunc("/v1/notify", handleNotify)
	fmt.Println("[ NOTIFICATION SERVICE ACTIVE ON PORT 8080 ]")
	log.Fatal(http.ListenAndServe(":8080", nil))
}
