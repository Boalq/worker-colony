package main

import (
	"net/http"

	"github.com/Boalq/worker-colony/internal/handler"
	"github.com/prometheus/client_golang/prometheus"
	"github.com/prometheus/client_golang/prometheus/collectors"
	"github.com/prometheus/client_golang/prometheus/promhttp"
)

func main() {
	reg := prometheus.NewRegistry()
	reg.MustRegister(
		collectors.NewGoCollector(),
		collectors.NewProcessCollector(collectors.ProcessCollectorOpts{}),
	)

	tsk := handler.NewTaskHandler(reg)

	// Set the amount of worker (bees) for concurrent work!
	for i := 1; i <= 3; i++ {
		go tsk.StartWorker(i)
	}

	mux := http.NewServeMux()

	//Handing a task to the http server
	mux.HandleFunc("POST /task", tsk.Tasks)

	// Checking on the state of the Task
	mux.HandleFunc("GET /task/{id}", tsk.GetTask)
	mux.Handle("/metrics", promhttp.HandlerFor(reg, promhttp.HandlerOpts{}))
	http.ListenAndServe("localhost:8080", mux)
}
