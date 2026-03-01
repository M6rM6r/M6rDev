<?php
header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');

function get_server_memory_usage() {
    $free = shell_exec('free');
    if (!$free) return "Unsupported";
    $free = (string)trim($free);
    $free_arr = explode("\n", $free);
    $mem = explode(" ", $free_arr[1]);
    $mem = array_filter($mem);
    $mem = array_merge($mem);
    $memory_usage = $mem[2] / $mem[1] * 100;
    return round($memory_usage, 2) . '%';
}

$stats = [
    'status' => 'online',
    'uptime' => @shell_exec('uptime -p') ?: 'Unknown',
    'memory_usage' => get_server_memory_usage(),
    'load_average' => function_exists('sys_getloadavg') ? sys_getloadavg() : 'Unknown',
    'php_version' => PHP_VERSION,
    'server_software' => $_SERVER['SERVER_SOFTWARE'] ?? 'Unknown',
    'timestamp' => time()
];

echo json_encode($stats);
?>
