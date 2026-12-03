% Example 4.17 - autocatalytic A + R -> 2R
t  = [0 2 4 6 7 8 9 10 12 14 17 20]';
CA = [1.000 .969 .879 .713 .599 .466 .342 .237 .099 .037 .011 .005]';
CA0 = 1.00;  CR0 = 0.02;  C0 = CA0 + CR0;   % invariant
CR = C0 - CA;
G  = log(CA0*CR./(CA*CR0))/C0;              % Eq. (4.39)
k  = (t'*G)/(t'*t);
r = -cdiff(t, CA);     % differential
x  = CA(2:end-1).*CR(2:end-1);
kd = (x'*r)/(x'*x);
fprintf('integral: k = %.3f, differential: k = %.3f\n', k, kd)
fprintf('t_max = %.1f min\n', log(CA0/CR0)/(C0*kd))

function d = cdiff(t, y)          % centered differences, Eq. (4.8)
dm = t(2:end-1) - t(1:end-2);  dp = t(3:end) - t(2:end-1);
d = (dp.*(y(2:end-1) - y(1:end-2))./dm ...
     + dm.*(y(3:end) - y(2:end-1))./dp)./(dm + dp);
end
