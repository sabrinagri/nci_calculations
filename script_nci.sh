#!/bin/bash
fragment1=(system1 system2)
fragment2=(molec1 molec2 molec3 molec4 molec5 molec6 molec7 molec8)

cd nci_calculations
for i in "${fragment1[@]}"; do
    for j in "${fragment2[@]}"; do
        (cd nci_${i}_${j} && critic2 < input.cri > input.cro)
    done
done
