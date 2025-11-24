#ifndef POWER7_UTIL_H
#define POWER7_UTIL_H

#include <stdio.h>
#include <math.h>
#include <stdint.h>

const double DIV_MAX = 99999999.9; 

double kl_divergence(double p, double q) {
    if (q == 0 && p == 0) {
        return 0;
    }
    else if (q == 0 && p != 0) {
        return DIV_MAX;
    }
    else if (q == 1 && p == 1) {
        return 0;
    }
    else if (q == 1 && p != 1) {
        return DIV_MAX;
    }
    else if (p == 0) {
        return log(1/(1-q));
    }
    else if (p == 1) {
        return log(1/q);
    }
    return p * log(p/q) + (1-p) * log((1-p)/(1-q));
}

double kl_confidence(uint64_t t, double emp_mean, uint64_t num_pulls, double precision = 1e-5, uint64_t max_iter = 50) {
    uint64_t n = 0;
    double lower_bound = emp_mean;
    double upper_bound = 1;
    while (n < max_iter && upper_bound - lower_bound > precision) {
        double q = (lower_bound + upper_bound) / 2;
        if (kl_divergence(emp_mean, q) > (log(1 + t * pow(log(t), 2)) / num_pulls)) {
            upper_bound = q;
        }
        else {
            lower_bound = q;
        }
        n++;
    }
    return (lower_bound + upper_bound) / 2;
}



#endif