% Example 6.2 - selectivity in a semibatch reactor
% A + B -> R, r1 = k1 CA CB;  2B -> S, r2 = k2 CB^2
k1 = 2.0;  k2 = 2.0;              % m3/(kmol h)
CBf = 4.0;  nBtot = 2.0;          % kmol/m3, kmol of B to add
opt = odeset('RelTol', 1e-9, 'MaxStep', 0.01);
for tf = [1 2 4]                  % addition time, h
    f = @(t, y) rhs(t, y, k1, k2, CBf, nBtot/CBf/tf*(t < tf));
    [~, Y] = ode45(f, [0 8], [2; 0; 0; 0; 1], opt);
    fprintf('feed in %g h: Y_R = %.2f\n', tf, Y(end, 3)/2)
end
f = @(t, y) rhs(t, y, k1, k2, CBf, 0);       % batch, V = 1.5 m3
[~, Y] = ode45(f, [0 8], [2; 2; 0; 0; 1.5], opt);
fprintf('batch:       Y_R = %.2f\n', Y(end, 3)/2)

function dy = rhs(~, y, k1, k2, CBf, vf)
CA = y(1)/y(5);  CB = y(2)/y(5);  V = y(5);
r1 = k1*CA*CB;  r2 = k2*CB^2;
dy = [-r1*V; vf*CBf - r1*V - 2*r2*V; r1*V; r2*V; vf];
end
